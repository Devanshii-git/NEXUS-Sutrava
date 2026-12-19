import argparse
import copy
import json
import os
import random

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
from sklearn.metrics import (
    accuracy_score,
    auc,
    average_precision_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader
from transformers import DistilBertTokenizer, get_linear_schedule_with_warmup

from requirement_classifier.dataset import RequirementDataset
from requirement_classifier.model import MODEL_NAME, create_model, save_model

DEFAULT_TRAIN_CSV = os.path.join("data", "requirement_classification", "train.csv")
DEFAULT_TEST_CSV = os.path.join("data", "requirement_classification", "test.csv")
DEFAULT_OUTPUT_DIR = os.path.join("requirement_classifier", "saved_model")
DEFAULT_METRICS_DIR = "output"
DEFAULT_EPOCHS = 5
DEFAULT_BATCH_SIZE = 16
DEFAULT_LR = 2e-5
DEFAULT_MAX_LEN = 128


def set_seed(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def evaluate_model(model: torch.nn.Module, dataloader: DataLoader, device: torch.device) -> dict:
    model.eval()
    all_preds, all_labels, all_probs = [], [], []
    with torch.no_grad():
        for batch in dataloader:
            input_ids = batch["input_ids"].to(device)
            attention_mask = batch["attention_mask"].to(device)
            labels = batch["labels"]
            outputs = model(input_ids=input_ids, attention_mask=attention_mask)
            logits = outputs.logits
            probs = torch.softmax(logits, dim=-1)[:, 1].cpu().numpy()
            preds = torch.argmax(logits, dim=1).cpu().numpy()
            all_preds.extend(preds.tolist())
            all_labels.extend(labels.tolist())
            all_probs.extend(probs.tolist())
    return {
        "accuracy": float(accuracy_score(all_labels, all_preds)),
        "precision": float(precision_score(all_labels, all_preds, zero_division=0)),
        "recall": float(recall_score(all_labels, all_preds, zero_division=0)),
        "f1": float(f1_score(all_labels, all_preds, zero_division=0)),
        "preds": all_preds,
        "labels": all_labels,
        "probs": all_probs,
    }


def train(
    train_csv: str,
    test_csv: str,
    output_dir: str,
    epochs: int,
    batch_size: int,
    lr: float,
    max_length: int,
    seed: int = 42,
    val_ratio: float = 0.20,
    metrics_dir: str | None = None,
) -> None:
    """
    Fine-tune DistilBERT using an internal stratified validation split carved
    from `train_csv` for checkpoint selection; `test_csv` is evaluated only
    once after training completes.
    """
    set_seed(seed)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    tokenizer = DistilBertTokenizer.from_pretrained(MODEL_NAME)
    full_train_df = pd.read_csv(train_csv)
    tr_df, val_df = train_test_split(
        full_train_df,
        test_size=val_ratio,
        stratify=full_train_df["label"],
        random_state=seed,
    )

    os.makedirs(output_dir, exist_ok=True)
    tr_split_csv = os.path.join(output_dir, "_train_split.csv")
    val_split_csv = os.path.join(output_dir, "_val_split.csv")
    tr_df.to_csv(tr_split_csv, index=False)
    val_df.to_csv(val_split_csv, index=False)

    train_dataset = RequirementDataset(tr_split_csv, tokenizer, max_length)
    val_dataset = RequirementDataset(val_split_csv, tokenizer, max_length)
    test_dataset = RequirementDataset(test_csv, tokenizer, max_length)

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

    model = create_model().to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
    total_steps = len(train_loader) * epochs
    scheduler = get_linear_schedule_with_warmup(
        optimizer,
        num_warmup_steps=int(0.1 * total_steps),
        num_training_steps=total_steps,
    )

    best_val_f1 = -1.0
    best_epoch = 0
    best_state = None
    epoch_history = []

    for epoch in range(1, epochs + 1):
        model.train()
        total_loss = 0.0
        for batch in train_loader:
            input_ids = batch["input_ids"].to(device)
            attention_mask = batch["attention_mask"].to(device)
            labels = batch["labels"].to(device)
            outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
            loss = outputs.loss
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            scheduler.step()
            total_loss += loss.item()

        avg_loss = total_loss / len(train_loader)
        val_metrics = evaluate_model(model, val_loader, device)
        epoch_history.append({
            "epoch": epoch,
            "train_loss": avg_loss,
            "val_accuracy": val_metrics["accuracy"],
            "val_precision": val_metrics["precision"],
            "val_recall": val_metrics["recall"],
            "val_f1": val_metrics["f1"],
        })
        print(
            f"Epoch {epoch}/{epochs}  Loss: {avg_loss:.4f}  "
            f"Val Acc: {val_metrics['accuracy']:.4f}  Val F1: {val_metrics['f1']:.4f}"
        )

        if val_metrics["f1"] >= best_val_f1:
            best_val_f1 = val_metrics["f1"]
            best_epoch = epoch
            best_state = copy.deepcopy(model.state_dict())

    model.load_state_dict(best_state)
    save_model(model, tokenizer, output_dir)

    # Single final evaluation on untouched test_csv
    te = evaluate_model(model, test_loader, device)
    y_true = np.array(te["labels"])
    y_pred = np.array(te["preds"])
    y_prob = np.array(te["probs"])
    roc_auc = float(roc_auc_score(y_true, y_prob))
    avg_prec = float(average_precision_score(y_true, y_prob))
    report = classification_report(
        y_true, y_pred, target_names=["Not Requirement", "Requirement"], output_dict=True
    )

    log_payload = {
        "seed": seed,
        "train_split_size": len(tr_df),
        "val_split_size": len(val_df),
        "test_size": len(y_true),
        "best_validation_f1": best_val_f1,
        "best_epoch": best_epoch,
        "total_epochs": epochs,
        "batch_size": batch_size,
        "learning_rate": lr,
        "max_length": max_length,
        "epoch_history": epoch_history,
        "final_test_metrics": {
            "accuracy": te["accuracy"],
            "precision": te["precision"],
            "recall": te["recall"],
            "f1_binary": te["f1"],
            "roc_auc": roc_auc,
            "average_precision": avg_prec,
        },
    }
    with open(os.path.join(output_dir, "training_log.json"), "w", encoding="utf-8") as f:
        json.dump(log_payload, f, indent=2)

    if metrics_dir:
        os.makedirs(metrics_dir, exist_ok=True)
        with open(os.path.join(metrics_dir, "classifier_training_log.json"), "w", encoding="utf-8") as f:
            json.dump(log_payload, f, indent=2)

        test_df = pd.read_csv(test_csv)
        preds_df = pd.DataFrame({
            "sentence": test_df["sentence"],
            "true_label": y_true,
            "pred_label": y_pred,
            "prob_not_requirement": 1.0 - y_prob,
            "prob_requirement": y_prob,
        })
        preds_df.to_csv(os.path.join(metrics_dir, "classifier_predictions.csv"), index=False, lineterminator="\n")

        cm_payload = {
            "model": "DistilBERT requirement classifier",
            "n_samples": int(len(y_true)),
            "selection_protocol": f"Internal stratified {len(tr_df)}/{len(val_df)} train/val split (seed={seed}); single evaluation on untouched test.csv",
            "accuracy": te["accuracy"],
            "precision_binary_or_pos": te["precision"],
            "recall_binary_or_pos": te["recall"],
            "f1_binary": te["f1"],
            "f1_micro": te["accuracy"],
            "f1_macro": report["macro avg"]["f1-score"],
            "f1_weighted": report["weighted avg"]["f1-score"],
            "precision_macro": report["macro avg"]["precision"],
            "recall_macro": report["macro avg"]["recall"],
            "roc_auc": roc_auc,
            "average_precision": avg_prec,
            "classification_report": report,
        }
        with open(os.path.join(metrics_dir, "classifier_metrics.json"), "w", encoding="utf-8") as f:
            json.dump(cm_payload, f, indent=2)

        # Regenerate dark-themed ROC curve (matching paper style)
        fpr, tpr, _ = roc_curve(y_true, y_prob)
        fig, ax = plt.subplots(figsize=(6.4, 5.6), dpi=200)
        fig.patch.set_facecolor("#1E2233")
        ax.set_facecolor("#24344D")
        ax.plot(fpr, tpr, lw=2.5, color="#3498DB", label=f"ROC Curve (AUC = {roc_auc:.4f})")
        ax.plot([0, 1], [0, 1], linestyle="--", lw=1.0, color="#94A3B8")
        ax.set_xlim([0.0, 1.0])
        ax.set_ylim([0.0, 1.05])
        ax.set_xlabel("False Positive Rate", color="white", fontsize=11)
        ax.set_ylabel("True Positive Rate", color="white", fontsize=11)
        ax.set_title("ROC Curve — Requirement Classifier (n = 100)", color="white", fontsize=12, fontweight="bold")
        ax.tick_params(colors="white")
        for sp in ax.spines.values():
            sp.set_edgecolor("#64748B")
        ax.legend(loc="lower right", facecolor="#1E2233", edgecolor="#64748B", labelcolor="white")
        plt.tight_layout()
        plt.savefig(os.path.join(metrics_dir, "roc_curve_classifier.png"), dpi=200)
        plt.savefig(os.path.join(metrics_dir, "roc_curve.png"), dpi=200)
        plt.close()

    for tmp_f in (tr_split_csv, val_split_csv):
        if os.path.exists(tmp_f):
            os.remove(tmp_f)

    print(
        f"\n✓ Final untouched test.csv metrics (best_epoch={best_epoch}, val_f1={best_val_f1:.4f}): "
        f"Acc={te['accuracy']:.4f} Prec={te['precision']:.4f} Rec={te['recall']:.4f} F1={te['f1']:.4f} AUC={roc_auc:.4f}"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fine-tune DistilBERT for requirement detection.")
    parser.add_argument("--train_csv", default=DEFAULT_TRAIN_CSV)
    parser.add_argument("--test_csv", default=DEFAULT_TEST_CSV)
    parser.add_argument("--output_dir", default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--metrics_dir", default=DEFAULT_METRICS_DIR)
    parser.add_argument("--epochs", type=int, default=DEFAULT_EPOCHS)
    parser.add_argument("--batch_size", type=int, default=DEFAULT_BATCH_SIZE)
    parser.add_argument("--lr", type=float, default=DEFAULT_LR)
    parser.add_argument("--max_length", type=int, default=DEFAULT_MAX_LEN)
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    train(
        train_csv=args.train_csv,
        test_csv=args.test_csv,
        output_dir=args.output_dir,
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        max_length=args.max_length,
        seed=args.seed,
        metrics_dir=args.metrics_dir,
    )
