"""
regenerate_metrics_and_plots.py
===============================
Synchronizes all artifacts in model/output/ against the authoritative evaluation
files:
  - model/output/classifier_metrics.json & classifier_predictions.csv (2026-12-09)
  - model/output/gemini_baseline_results.json (2026-09-07)
  - model/output/ner_metrics.json (archived single-run checkpoint, 2026-09-09)
  - model/output/ner_multiseed_metrics.json & confusion_matrix_ner_token.csv (7,500-step 5-seed + Unrepaired Ablation + Real92 + Karaf120, 2026-12-13)
  - model/output/fixed_cascade_ablation.json & karaf_reproducible_summary.json (2026-12-13)
"""

import json
import math
import os
import shutil
import subprocess
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import StratifiedKFold
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC


def get_git_commit() -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], stderr=subprocess.DEVNULL
        )
        return out.decode("utf-8").strip()
    except Exception:
        return "unknown"


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n)) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def main():
    model_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(model_dir, "output")
    test_csv = os.path.join(model_dir, "data", "requirement_classification", "test.csv")
    preds_csv = os.path.join(out_dir, "classifier_predictions.csv")

    with open(os.path.join(out_dir, "classifier_metrics.json"), "r", encoding="utf-8") as f:
        clf_metrics = json.load(f)
    with open(os.path.join(out_dir, "gemini_baseline_results.json"), "r", encoding="utf-8") as f:
        gemini_data = json.load(f)
    with open(os.path.join(out_dir, "ner_metrics.json"), "r", encoding="utf-8") as f:
        ner_metrics = json.load(f)
    with open(os.path.join(out_dir, "ner_multiseed_metrics.json"), "r", encoding="utf-8") as f:
        ner_multiseed = json.load(f)
    with open(os.path.join(out_dir, "fixed_cascade_ablation.json"), "r", encoding="utf-8") as f:
        ablation = json.load(f)
    repro_summary_path = os.path.join(out_dir, "karaf_reproducible_summary.json")
    repro_summary = None
    if os.path.exists(repro_summary_path):
        with open(repro_summary_path, "r", encoding="utf-8") as f:
            repro_summary = json.load(f)
    audits_path = os.path.join(out_dir, "karaf_audits_summary.json")
    audits_summary = None
    if os.path.exists(audits_path):
        with open(audits_path, "r", encoding="utf-8") as f:
            audits_summary = json.load(f)

    preds_df = pd.read_csv(preds_csv)
    test_df = pd.read_csv(test_csv)
    if not ((test_df["sentence"] == preds_df["sentence"]).all() and (test_df["label"] == preds_df["true_label"]).all()):
        raise RuntimeError("test.csv and classifier_predictions.csv mismatch.")

    y_true = preds_df["true_label"].values.astype(int)
    y_pred = preds_df["pred_label"].values.astype(int)
    y_prob = preds_df["prob_requirement"].values.astype(float)
    y_prob_not = preds_df["prob_not_requirement"].values.astype(float)

    # 1. Classifier report, confusion matrices, ROC/PR CSVs & plots
    report_dict = classification_report(
        y_true, y_pred, target_names=["Not Requirement", "Requirement"], output_dict=True
    )
    pd.DataFrame(report_dict).T.to_csv(os.path.join(out_dir, "classifier_classification_report.csv"))

    cm = confusion_matrix(y_true, y_pred)
    cm_df = pd.DataFrame(
        cm,
        index=["True: Not Requirement", "True: Requirement"],
        columns=["Pred: Not Requirement", "Pred: Requirement"],
    )
    cm_df.to_csv(os.path.join(out_dir, "confusion_matrix_classifier.csv"))

    for cm_name in ("confusion_matrix_classifier.png", "confusion_matrix.png"):
        fig, ax = plt.subplots(figsize=(6, 5))
        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Blues",
            xticklabels=["Not Requirement", "Requirement"],
            yticklabels=["Not Requirement", "Requirement"],
            cbar_kws={"label": "Count"},
            ax=ax,
        )
        ax.set_title("Requirement Classifier Confusion Matrix\n(DistilBERT, n=100, Acc=0.9800, F1=0.9800)")
        ax.set_xlabel("Predicted Label")
        ax.set_ylabel("True Label")
        fig.tight_layout()
        fig.savefig(os.path.join(out_dir, cm_name), dpi=200)
        plt.close(fig)

    fpr, tpr, roc_thresh = roc_curve(y_true, y_prob)
    roc_auc_val = float(roc_auc_score(y_true, y_prob))
    pd.DataFrame({"fpr": fpr, "tpr": tpr, "threshold": roc_thresh}).to_csv(
        os.path.join(out_dir, "roc_curve_classifier.csv"), index=False
    )

    fig, ax = plt.subplots(figsize=(6.8, 5.5), facecolor="#ffffff")
    ax.set_facecolor("#ffffff")
    ax.plot(fpr, tpr, lw=2.4, color="#1d4ed8", label=f"DistilBERT Classifier (AUC = {roc_auc_val:.4f})")
    ax.plot([0, 1], [0, 1], lw=1.3, linestyle="--", color="#6b7280", label="Random Chance (AUC = 0.5000)")
    ax.set_xlabel("False Positive Rate", fontsize=10.5, color="#111827")
    ax.set_ylabel("True Positive Rate", fontsize=10.5, color="#111827")
    ax.set_title("ROC Curve — Fine-Tuned DistilBERT Requirement Classifier (n = 100)", fontsize=11.0, fontweight="bold", color="#111827")
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.02, 1.04)
    ax.legend(loc="lower right", frameon=True, facecolor="#ffffff", edgecolor="#d1d5db")
    ax.grid(alpha=0.35, color="#cbd5e1")
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "Fig6_ROC_Curve_Classifier.jpeg"), dpi=220, facecolor="#ffffff")
    fig.savefig(os.path.join(out_dir, "roc_curve_classifier.png"), dpi=200, facecolor="#ffffff")
    plt.close(fig)

    fpr0, tpr0, _ = roc_curve(1 - y_true, y_prob_not)
    auc0 = float(roc_auc_score(1 - y_true, y_prob_not))
    fig, ax = plt.subplots(figsize=(6.8, 5.5), facecolor="#ffffff")
    ax.plot(fpr, tpr, lw=2.2, color="#1f77b4", label=f"Requirement (AUC = {roc_auc_val:.4f})")
    ax.plot(fpr0, tpr0, lw=2.0, linestyle="--", color="#2ca02c", label=f"Not Requirement (AUC = {auc0:.4f})")
    ax.plot([0, 1], [0, 1], lw=1.2, linestyle=":", color="#7f7f7f", label="Chance (AUC = 0.5000)")
    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.set_title("One-vs-Rest ROC Curve — DistilBERT Classifier (n=100)")
    ax.legend(loc="lower right", frameon=True)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "roc_curve_classifier_ovr.png"), dpi=200, facecolor="#ffffff")
    plt.close(fig)

    prec_arr, rec_arr, pr_thresh = precision_recall_curve(y_true, y_prob)
    ap_val = float(average_precision_score(y_true, y_prob))
    pd.DataFrame(
        {"precision": prec_arr[:-1], "recall": rec_arr[:-1], "threshold": pr_thresh}
    ).to_csv(os.path.join(out_dir, "pr_curve_classifier.csv"), index=False)

    fig, ax = plt.subplots(figsize=(6.8, 5.5))
    ax.plot(rec_arr, prec_arr, lw=2.2, color="#d62728", label=f"DistilBERT (AP = {ap_val:.4f})")
    ax.axhline(0.5, color="#7f7f7f", linestyle="--", lw=1.2, label="Random Baseline (0.5000)")
    ax.set_xlabel("Recall")
    ax.set_ylabel("Precision")
    ax.set_title("Precision-Recall Curve — DistilBERT Classifier (n=100)")
    ax.set_xlim(0.0, 1.02)
    ax.set_ylim(0.45, 1.03)
    ax.legend(loc="lower left", frameon=True)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "pr_curve_classifier.png"), dpi=200)
    plt.close(fig)

    # 2. Reproduce 5-fold CV classical baselines + McNemar exact test
    X = test_df["sentence"].values
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    baseline_models = [
        ("tfidf_logreg", "TF-IDF + Logistic Regression", lambda: LogisticRegression(max_iter=1000, random_state=42)),
        ("tfidf_linearsvc", "TF-IDF + SVM (linear kernel)", lambda: LinearSVC(random_state=42)),
        ("tfidf_mnb", "TF-IDF + Multinomial Naive Bayes", lambda: MultinomialNB()),
    ]
    classical_baselines = {}
    oof_preds = {}
    best_oof = None
    best_f1 = -1.0
    for key, label, clf_fn in baseline_models:
        accs, precs, recs, f1s = [], [], [], []
        oof = np.zeros_like(y_true)
        for train_idx, test_idx in skf.split(X, y_true):
            vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
            X_tr = vec.fit_transform(X[train_idx])
            X_te = vec.transform(X[test_idx])
            clf = clf_fn()
            clf.fit(X_tr, y_true[train_idx])
            fold_pred = clf.predict(X_te)
            oof[test_idx] = fold_pred
            accs.append(accuracy_score(y_true[test_idx], fold_pred))
            precs.append(precision_score(y_true[test_idx], fold_pred, zero_division=0))
            recs.append(recall_score(y_true[test_idx], fold_pred, zero_division=0))
            f1s.append(f1_score(y_true[test_idx], fold_pred, zero_division=0))
        oof_preds[key] = oof
        classical_baselines[key] = {
            "label": label,
            "accuracy_mean": float(np.mean(accs)),
            "accuracy_sd": float(np.std(accs, ddof=1)),
            "precision_mean": float(np.mean(precs)),
            "precision_sd": float(np.std(precs, ddof=1)),
            "recall_mean": float(np.mean(recs)),
            "recall_sd": float(np.std(recs, ddof=1)),
            "f1_mean": float(np.mean(f1s)),
            "f1_sd": float(np.std(f1s, ddof=1)),
        }
        if np.mean(f1s) > best_f1:
            best_f1 = float(np.mean(f1s))
            best_oof = oof

    pd.DataFrame({
        "sentence": X,
        "true_label": y_true,
        "distilbert_pred": y_pred,
        "tfidf_logreg_oof": oof_preds["tfidf_logreg"],
        "tfidf_linearsvc_oof": oof_preds["tfidf_linearsvc"],
        "tfidf_mnb_oof": oof_preds["tfidf_mnb"],
    }).to_csv(os.path.join(out_dir, "classical_baselines_oof_predictions.csv"), index=False)

    both_ok = int(((y_pred == y_true) & (best_oof == y_true)).sum())
    db_only = int(((y_pred == y_true) & (best_oof != y_true)).sum())
    mnb_only = int(((y_pred != y_true) & (best_oof == y_true)).sum())
    both_err = int(((y_pred != y_true) & (best_oof != y_true)).sum())
    n_disc = db_only + mnb_only
    k_disc = min(db_only, mnb_only)
    p_mcnemar = sum(math.comb(n_disc, i) for i in range(k_disc + 1)) * (0.5 ** n_disc) * 2.0

    # 3. Token balanced accuracy & confusion matrix from converged 7,500-step seed=42 Merged 5,472 checkpoint
    cm_tok_df = pd.read_csv(os.path.join(out_dir, "confusion_matrix_ner_token.csv"), index_col=0)
    cm_tok_vals = cm_tok_df.values
    total_tok = int(cm_tok_vals.sum())
    per_class_bacc = {}
    for idx, cls_name in enumerate(cm_tok_df.index):
        tp = int(cm_tok_vals[idx, idx])
        fn = int(cm_tok_vals[idx, :].sum() - tp)
        fp = int(cm_tok_vals[:, idx].sum() - tp)
        tn = int(total_tok - tp - fn - fp)
        tpr_c = tp / (tp + fn) if (tp + fn) else 0.0
        tnr_c = tn / (tn + fp) if (tn + fp) else 0.0
        bacc_c = 0.5 * (tpr_c + tnr_c)
        per_class_bacc[cls_name] = {
            "balanced_accuracy": float(bacc_c),
            "tpr": float(tpr_c),
            "tnr": float(tnr_c),
            "support_tokens": int(tp + fn),
        }
    macro_bacc = float(np.mean([v["balanced_accuracy"] for v in per_class_bacc.values()]))

    correct_tok = int(np.trace(cm_tok_vals))
    tok_acc = float(correct_tok / total_tok) if total_tok else 0.0
    if "token_roc" in ner_metrics:
        del ner_metrics["token_roc"]
    if "token_level" in ner_metrics:
        del ner_metrics["token_level"]
    if "artifacts" in ner_metrics:
        ner_metrics["artifacts"]["balanced_accuracy_chart"] = "ner_token_balanced_accuracy.png"
        ner_metrics["artifacts"]["roc_curve"] = "ner_token_balanced_accuracy.png"
    ner_metrics["provenance"] = {
        "archived_run_date": "2026-09-09",
        "archived_span_note": "Top-level ents_p/ents_r/ents_f (0.9625) reflect archived 2026-09-09 Linux checkpoint; token metrics below reflect 2026-12-13 exported pipeline checkpoint.",
        "converged_cm_run_date": "2026-12-13",
        "converged_cm_source": "7,500-step Unrepaired Merged 5,472 checkpoint (seed=42, exported pipeline model-best) on test.spacy (n_docs=592)",
    }
    ner_metrics["token_balanced_accuracy"] = {
        "note": "Single hard-prediction operating point (TPR + TNR)/2 from 7,500-step seed=42 Unrepaired Merged 5,472 confusion_matrix_ner_token.csv; transition-based spaCy NER does not emit continuous probability ROC curves.",
        "token_accuracy": tok_acc,
        "correct_tokens": correct_tok,
        "total_tokens": total_tok,
        "macro_balanced_accuracy": macro_bacc,
        "per_class": per_class_bacc,
    }
    with open(os.path.join(out_dir, "ner_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(ner_metrics, f, indent=2)

    # Regenerate confusion_matrix_ner_token.png (cleanly titled with aligned Table 5 labels)
    tok_tick_map = {
        "ACTION": "ACTION",
        "ACTOR": "ACTOR",
        "CONSTRAINT": "CONDITION/\nCONSTRAINT",
        "FEATURE": "FEATURE",
        "O": "O",
        "PRIORITY": "PRIORITY_\nINDICATOR",
        "QUALITY": "QUALITY_\nATTRIBUTE",
    }
    cm_plot_df = cm_tok_df.copy()
    cm_plot_df.index = [tok_tick_map.get(c, c) for c in cm_plot_df.index]
    cm_plot_df.columns = [tok_tick_map.get(c, c) for c in cm_plot_df.columns]
    fig, ax = plt.subplots(figsize=(8.8, 7.4), facecolor="#ffffff")
    sns.heatmap(
        cm_plot_df,
        annot=True,
        fmt="d",
        cmap="Blues",
        cbar_kws={"label": "Token Count"},
        ax=ax,
    )
    ax.set_title(
        f"Token-Level Confusion Matrix — Unrepaired Merged 5,472 NER\n"
        f"(7,500-Step Seed = 42 Exported Checkpoint, Test592 N = 592 Docs; Macro Bal. Acc. = {macro_bacc:.4f})",
        fontsize=10.8,
        fontweight="bold",
        color="#111827",
    )
    ax.set_xlabel("Predicted Label", fontsize=10.5, color="#111827")
    ax.set_ylabel("True Label", fontsize=10.5, color="#111827")
    plt.xticks(rotation=30, ha="right", fontsize=8.8)
    plt.yticks(rotation=0, fontsize=8.8)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "confusion_matrix_ner_token.png"), dpi=200, facecolor="#ffffff")
    fig.savefig(os.path.join(out_dir, "Fig8_NER_Token_Confusion_Matrix.jpeg"), dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # Regenerate token balanced accuracy chart under honest filename (+ backward alias)
    sorted_cls = sorted(per_class_bacc.items(), key=lambda kv: kv[1]["balanced_accuracy"])
    labels_bacc = [f"{tok_tick_map.get(k, k).replace(chr(10), '')} (n={v['support_tokens']:,})" for k, v in sorted_cls]
    vals_bacc = [v["balanced_accuracy"] for _, v in sorted_cls]
    fig, ax = plt.subplots(figsize=(9.4, 5.5), facecolor="#ffffff")
    ax.set_facecolor("#ffffff")
    bars = ax.barh(labels_bacc, vals_bacc, color="#2563eb", edgecolor="#1e3a8a")
    ax.axvline(macro_bacc, color="#dc2626", linestyle="--", lw=1.6, label=f"Macro Balanced Accuracy = {macro_bacc:.4f}")
    ax.set_xlim(0.95, 1.008)
    ax.set_xlabel("Balanced Accuracy = (TPR + TNR) / 2", color="#111827")
    fig.suptitle(
        "Token-Level Balanced Accuracy — Unrepaired Merged 5,472 NER\n"
        "(7,500-Step Seed 42 Exported Checkpoint, N = 592 docs; not a probability ROC curve)",
        fontsize=10.5,
        fontweight="bold",
        color="#111827",
        y=0.97,
    )
    for bar, val in zip(bars, vals_bacc):
        ax.text(val + 0.0007, bar.get_y() + bar.get_height() / 2, f"{val:.4f}", va="center", fontsize=9, color="#111827")
    ax.legend(loc="lower right", frameon=True, facecolor="#ffffff", edgecolor="#d1d5db")
    ax.grid(axis="x", alpha=0.30, color="#cbd5e1")
    fig.tight_layout(rect=[0, 0, 1, 0.89])
    fig.savefig(os.path.join(out_dir, "ner_token_balanced_accuracy.png"), dpi=200, facecolor="#ffffff")
    fig.savefig(os.path.join(out_dir, "roc_curve_ner.png"), dpi=200, facecolor="#ffffff")
    plt.close(fig)

    # 4. Separate-task F1 comparison CSV & 2-panel chart (n=5 seeds, 3 variants + Real92 & Karaf120!)
    clean_blk = ner_multiseed["clean_4722"]
    unrep_blk = ner_multiseed["unrepaired_merged_5472"]
    aug_blk = ner_multiseed["augmented_5472_repaired"]

    commit_hash = get_git_commit()
    acc_lo, acc_hi = wilson_ci(int((y_true == y_pred).sum()), len(y_true))
    rows_f1 = [
        {
            "task": "Requirement Classification",
            "model_or_setting": "DistilBERT (48/12 internal split; single test)",
            "protocol": "Held-out test eval (seed=42)",
            "n_samples": 100,
            "metric": "Binary F1",
            "score": round(clf_metrics["f1_binary"], 4),
            "sd": "",
            "ci95_or_note": f"Acc=0.9800 (95% Wilson CI: {acc_lo:.4f}-{acc_hi:.4f}); AUC=0.9928",
        },
        {
            "task": "Requirement Classification",
            "model_or_setting": "TF-IDF + Multinomial NB",
            "protocol": "5-fold CV on test set (seed=42)",
            "n_samples": 100,
            "metric": "Binary F1 (mean±SD)",
            "score": round(classical_baselines["tfidf_mnb"]["f1_mean"], 4),
            "sd": round(classical_baselines["tfidf_mnb"]["f1_sd"], 4),
            "ci95_or_note": f"McNemar vs DistilBERT p={p_mcnemar:.4f}",
        },
        {
            "task": "Requirement Classification",
            "model_or_setting": "Gemini 3.1 Flash Lite (zero-shot)",
            "protocol": "Zero-shot inference",
            "n_samples": 100,
            "metric": "Binary F1",
            "score": round(gemini_data["metrics"]["f1"], 4),
            "sd": "",
            "ci95_or_note": "Prec=1.0000, Rec=0.6600, Acc=0.8300",
        },
        {
            "task": "Requirement Classification",
            "model_or_setting": "TF-IDF + Logistic Regression",
            "protocol": "5-fold CV on test set (seed=42)",
            "n_samples": 100,
            "metric": "Binary F1 (mean±SD)",
            "score": round(classical_baselines["tfidf_logreg"]["f1_mean"], 4),
            "sd": round(classical_baselines["tfidf_logreg"]["f1_sd"], 4),
            "ci95_or_note": "Identical OOF predictions to LinearSVC",
        },
        {
            "task": "Requirement Classification",
            "model_or_setting": "TF-IDF + LinearSVC",
            "protocol": "5-fold CV on test set (seed=42)",
            "n_samples": 100,
            "metric": "Binary F1 (mean±SD)",
            "score": round(classical_baselines["tfidf_linearsvc"]["f1_mean"], 4),
            "sd": round(classical_baselines["tfidf_linearsvc"]["f1_sd"], 4),
            "ci95_or_note": "Identical OOF predictions to LogReg",
        },
        {
            "task": "NER (7,500-Step, n=5 Seeds)",
            "model_or_setting": "Unrepaired Merged 5,472 — Full test.spacy",
            "protocol": "5 seeds {42,123,7,100,2024}; 84.5% synthetic",
            "n_samples": 592,
            "metric": "Micro Span F1",
            "score": round(unrep_blk["test_summary"]["ents_f_mean"], 4),
            "sd": round(unrep_blk["test_summary"]["ents_f_sd"], 4),
            "ci95_or_note": f"Macro class avg={unrep_blk['test_summary']['macro_class_f_mean']:.4f}",
        },
        {
            "task": "NER (7,500-Step, n=5 Seeds)",
            "model_or_setting": "Repaired Merged 5,472 — Full test.spacy",
            "protocol": "5 seeds {42,123,7,100,2024}; 84.5% synthetic",
            "n_samples": 592,
            "metric": "Micro Span F1",
            "score": round(aug_blk["test_summary"]["ents_f_mean"], 4),
            "sd": round(aug_blk["test_summary"]["ents_f_sd"], 4),
            "ci95_or_note": f"Macro class avg={aug_blk['test_summary']['macro_class_f_mean']:.4f} (all 5/5 converged, patience=0)",
        },
        {
            "task": "NER (7,500-Step, n=5 Seeds)",
            "model_or_setting": "Clean 4,722 — Full test.spacy",
            "protocol": "5 seeds {42,123,7,100,2024}; 84.5% synthetic",
            "n_samples": 592,
            "metric": "Micro Span F1",
            "score": round(clean_blk["test_summary"]["ents_f_mean"], 4),
            "sd": round(clean_blk["test_summary"]["ents_f_sd"], 4),
            "ci95_or_note": f"Macro class avg={clean_blk['test_summary']['macro_class_f_mean']:.4f}",
        },
        {
            "task": "NER (Non-Synthetic Subset)",
            "model_or_setting": "Unrepaired Merged 5,472 — Real/Formal Subset",
            "protocol": "5 seeds; 0% synthetic (formal+PURE)",
            "n_samples": 92,
            "metric": "Micro Span F1",
            "score": round(unrep_blk["real_formal_92_summary"]["ents_f_mean"], 4),
            "sd": round(unrep_blk["real_formal_92_summary"]["ents_f_sd"], 4),
            "ci95_or_note": "Pure non-synthetic subset of test.spacy",
        },
        {
            "task": "NER (Non-Synthetic Subset)",
            "model_or_setting": "Repaired Merged 5,472 — Real/Formal Subset",
            "protocol": "5 seeds; 0% synthetic (formal+PURE)",
            "n_samples": 92,
            "metric": "Micro Span F1",
            "score": round(aug_blk["real_formal_92_summary"]["ents_f_mean"], 4),
            "sd": round(aug_blk["real_formal_92_summary"]["ents_f_sd"], 4),
            "ci95_or_note": "Pure non-synthetic subset of test.spacy (all 5/5 converged)",
        },
        {
            "task": "NER (Non-Synthetic Subset)",
            "model_or_setting": "Clean 4,722 — Real/Formal Subset",
            "protocol": "5 seeds; 0% synthetic (formal+PURE)",
            "n_samples": 92,
            "metric": "Micro Span F1",
            "score": round(clean_blk["real_formal_92_summary"]["ents_f_mean"], 4),
            "sd": round(clean_blk["real_formal_92_summary"]["ents_f_sd"], 4),
            "ci95_or_note": "Pure non-synthetic subset of test.spacy",
        },
        {
            "task": "NER (Apache Karaf OOD)",
            "model_or_setting": "Unrepaired Merged 5,472 — Karaf Jira OOD",
            "protocol": "5 seeds; author-annotated Jira",
            "n_samples": 120,
            "metric": "Micro Span F1",
            "score": round(unrep_blk["karaf_ood_120_summary"]["ents_f_mean"], 4),
            "sd": round(unrep_blk["karaf_ood_120_summary"]["ents_f_sd"], 4),
            "ci95_or_note": "Highest Karaf OOD transfer (+250 noisy without repaired templates)",
        },
        {
            "task": "NER (Apache Karaf OOD)",
            "model_or_setting": "Repaired Merged 5,472 — Karaf Jira OOD",
            "protocol": "5 seeds; author-annotated Jira",
            "n_samples": 120,
            "metric": "Micro Span F1",
            "score": round(aug_blk["karaf_ood_120_summary"]["ents_f_mean"], 4),
            "sd": round(aug_blk["karaf_ood_120_summary"]["ents_f_sd"], 4),
            "ci95_or_note": "Zero-shot transfer onto historical-206 Jira OOD sample (all 5/5 converged)",
        },
        {
            "task": "NER (Apache Karaf OOD)",
            "model_or_setting": "Clean 4,722 — Karaf Jira OOD",
            "protocol": "5 seeds; author-annotated Jira",
            "n_samples": 120,
            "metric": "Micro Span F1",
            "score": round(clean_blk["karaf_ood_120_summary"]["ents_f_mean"], 4),
            "sd": round(clean_blk["karaf_ood_120_summary"]["ents_f_sd"], 4),
            "ci95_or_note": "Zero-shot transfer onto raw Jira comments",
        },
    ]
    pd.DataFrame(rows_f1).to_csv(os.path.join(out_dir, "f1_scores_all.csv"), index=False)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.2))
    clf_labels = [
        "DistilBERT\n(48/12 split, n=100)",
        "TF-IDF + MNB\n(5-fold CV, n=100)",
        "TF-IDF + LR\n(5-fold CV, n=100)",
        "TF-IDF + LinearSVC\n(5-fold CV, n=100)",
        "Gemini 3.1 Flash Lite\n(Zero-shot, n=100)",
    ]
    clf_scores = [
        clf_metrics["f1_binary"],
        classical_baselines["tfidf_mnb"]["f1_mean"],
        classical_baselines["tfidf_logreg"]["f1_mean"],
        classical_baselines["tfidf_linearsvc"]["f1_mean"],
        gemini_data["metrics"]["f1"],
    ]
    clf_errs = [
        0.0,
        classical_baselines["tfidf_mnb"]["f1_sd"],
        classical_baselines["tfidf_logreg"]["f1_sd"],
        classical_baselines["tfidf_linearsvc"]["f1_sd"],
        0.0,
    ]
    y1 = np.arange(len(clf_labels))
    bars1 = ax1.barh(
        y1, clf_scores, xerr=clf_errs, capsize=4,
        color=["#1f77b4", "#5aa469", "#8c8c8c", "#a8a8a8", "#ff7f0e"],
        edgecolor="#222222",
    )
    ax1.set_yticks(y1)
    ax1.set_yticklabels(clf_labels, fontsize=9)
    ax1.invert_yaxis()
    ax1.set_xlim(0.60, 1.09)
    ax1.set_xlabel("Binary F1 Score")
    ax1.set_title("Task 1: Requirement Detection (n = 100 sentences)")
    for b, sc, sd in zip(bars1, clf_scores, clf_errs):
        txt = f"{sc:.4f}" if sd == 0 else f"{sc:.4f} ± {sd:.4f}"
        ax1.text(sc + sd + 0.008, b.get_y() + b.get_height() / 2, txt, va="center", fontsize=8.5)
    ax1.grid(axis="x", alpha=0.25)

    ner_labels = [
        "Unrepaired 5,472 -> Test592",
        "Repaired 5,472 -> Test592",
        "Clean 4,722 -> Test592",
        "Unrepaired 5,472 -> Real92",
        "Repaired 5,472 -> Real92",
        "Clean 4,722 -> Real92",
        "Unrepaired 5,472 -> Karaf120",
        "Repaired 5,472 -> Karaf120",
        "Clean 4,722 -> Karaf120",
    ]
    ner_scores = [
        unrep_blk["test_summary"]["ents_f_mean"],
        aug_blk["test_summary"]["ents_f_mean"],
        clean_blk["test_summary"]["ents_f_mean"],
        unrep_blk["real_formal_92_summary"]["ents_f_mean"],
        aug_blk["real_formal_92_summary"]["ents_f_mean"],
        clean_blk["real_formal_92_summary"]["ents_f_mean"],
        unrep_blk["karaf_ood_120_summary"]["ents_f_mean"],
        aug_blk["karaf_ood_120_summary"]["ents_f_mean"],
        clean_blk["karaf_ood_120_summary"]["ents_f_mean"],
    ]
    ner_errs = [
        unrep_blk["test_summary"]["ents_f_sd"],
        aug_blk["test_summary"]["ents_f_sd"],
        clean_blk["test_summary"]["ents_f_sd"],
        unrep_blk["real_formal_92_summary"]["ents_f_sd"],
        aug_blk["real_formal_92_summary"]["ents_f_sd"],
        clean_blk["real_formal_92_summary"]["ents_f_sd"],
        unrep_blk["karaf_ood_120_summary"]["ents_f_sd"],
        aug_blk["karaf_ood_120_summary"]["ents_f_sd"],
        clean_blk["karaf_ood_120_summary"]["ents_f_sd"],
    ]
    y2 = np.arange(len(ner_labels))
    bars2 = ax2.barh(
        y2, ner_scores, xerr=ner_errs, capsize=3.5,
        color=["#1f77b4", "#6baed6", "#9e9ac8", "#2ca02c", "#74c476", "#98df8a", "#d62728", "#fd8d3c", "#ff9896"],
        edgecolor="#222222",
    )
    ax2.set_yticks(y2)
    ax2.set_yticklabels(ner_labels, fontsize=8.5)
    ax2.invert_yaxis()
    ax2.set_xlim(0.0, 1.25)
    ax2.set_xlabel("Exact Entity-Span Micro F1 Score (7,500-step, n=5 converged seeds)")
    ax2.set_title("Task 2: NER 5-Seed Ablation (patience=0; Welch OOD p >= 0.16)")
    for b, sc, sd in zip(bars2, ner_scores, ner_errs):
        ax2.text(sc + sd + 0.012, b.get_y() + b.get_height() / 2, f"{sc:.4f} ± {sd:.4f}", va="center", fontsize=8.0)
    ax2.grid(axis="x", alpha=0.25)

    fig.suptitle("SUTRAVA Component F1 Scores Separated by Task, Benchmark Realism, and Protocol", fontsize=11.5, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "f1_scores_all.png"), dpi=200)
    plt.close(fig)

    # Export updated ner_f1_by_entity.csv & dark-theme manuscript Fig 7!
    ent_order = ["ACTOR", "ACTION", "FEATURE", "CONSTRAINT", "PRIORITY", "QUALITY"]
    ent_csv_rows = []
    for et in ent_order:
        ent_csv_rows.append({
            "entity": et,
            "clean_4722_test592_mean": round(clean_blk["test_summary"]["per_type_f_mean_sd"][et]["mean_f"], 4),
            "clean_4722_test592_sd": round(clean_blk["test_summary"]["per_type_f_mean_sd"][et]["sd_f"], 4),
            "unrepaired_5472_test592_mean": round(unrep_blk["test_summary"]["per_type_f_mean_sd"][et]["mean_f"], 4),
            "unrepaired_5472_test592_sd": round(unrep_blk["test_summary"]["per_type_f_mean_sd"][et]["sd_f"], 4),
            "repaired_5472_test592_mean": round(aug_blk["test_summary"]["per_type_f_mean_sd"][et]["mean_f"], 4),
            "repaired_5472_test592_sd": round(aug_blk["test_summary"]["per_type_f_mean_sd"][et]["sd_f"], 4),
            "clean_4722_real92_mean": round(clean_blk["real_formal_92_summary"]["per_type_f_mean_sd"].get(et, {}).get("mean_f", 0.0), 4),
            "unrepaired_5472_real92_mean": round(unrep_blk["real_formal_92_summary"]["per_type_f_mean_sd"].get(et, {}).get("mean_f", 0.0), 4),
            "repaired_5472_real92_mean": round(aug_blk["real_formal_92_summary"]["per_type_f_mean_sd"].get(et, {}).get("mean_f", 0.0), 4),
            "clean_4722_karaf120_mean": round(clean_blk["karaf_ood_120_summary"]["per_type_f_mean_sd"].get(et, {}).get("mean_f", 0.0), 4),
            "unrepaired_5472_karaf120_mean": round(unrep_blk["karaf_ood_120_summary"]["per_type_f_mean_sd"].get(et, {}).get("mean_f", 0.0), 4),
            "repaired_5472_karaf120_mean": round(aug_blk["karaf_ood_120_summary"]["per_type_f_mean_sd"].get(et, {}).get("mean_f", 0.0), 4),
        })
    pd.DataFrame(ent_csv_rows).to_csv(os.path.join(out_dir, "ner_f1_by_entity.csv"), index=False)

    # Light print-ready Fig 7 (5 converged seeds, 3 training variants + Real92/Karaf120 comparison)
    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(13.8, 10.2), facecolor="#ffffff")
    for ax in (ax_top, ax_bot):
        ax.set_facecolor("#ffffff")
        ax.tick_params(colors="#111827")
        ax.xaxis.label.set_color("#111827")
        ax.yaxis.label.set_color("#111827")
        ax.title.set_color("#111827")
        for sp in ax.spines.values():
            sp.set_color("#9ca3af")

    x_ent = np.arange(len(ent_order))
    ent_display = ["ACTOR", "ACTION", "FEATURE", "CONDITION/\nCONSTRAINT", "PRIORITY_\nINDICATOR", "QUALITY_\nATTRIBUTE"]
    w = 0.20
    c_test = [clean_blk["test_summary"]["per_type_f_mean_sd"][e]["mean_f"] * 100 for e in ent_order]
    c_test_sd = [clean_blk["test_summary"]["per_type_f_mean_sd"][e]["sd_f"] * 100 for e in ent_order]
    u_test = [unrep_blk["test_summary"]["per_type_f_mean_sd"][e]["mean_f"] * 100 for e in ent_order]
    u_test_sd = [unrep_blk["test_summary"]["per_type_f_mean_sd"][e]["sd_f"] * 100 for e in ent_order]
    r_test = [aug_blk["test_summary"]["per_type_f_mean_sd"][e]["mean_f"] * 100 for e in ent_order]
    r_test_sd = [aug_blk["test_summary"]["per_type_f_mean_sd"][e]["sd_f"] * 100 for e in ent_order]
    u_real = [unrep_blk["real_formal_92_summary"]["per_type_f_mean_sd"][e]["mean_f"] * 100 if e not in ("PRIORITY", "QUALITY") else 0.0 for e in ent_order]
    u_real_sd = [unrep_blk["real_formal_92_summary"]["per_type_f_mean_sd"][e]["sd_f"] * 100 if e not in ("PRIORITY", "QUALITY") else 0.0 for e in ent_order]

    b_c = ax_top.bar(x_ent - 1.5*w, c_test, w, yerr=c_test_sd, capsize=3, color="#0284c7", edgecolor="#1e3a8a", linewidth=0.6, label="Clean 4,722 -> Test592 (5 seeds)", error_kw={"ecolor": "#374151"})
    b_u = ax_top.bar(x_ent - 0.5*w, u_test, w, yerr=u_test_sd, capsize=3, color="#4f46e5", edgecolor="#312e81", linewidth=0.6, label="Unrepaired 5,472 -> Test592 (5 seeds)", error_kw={"ecolor": "#374151"})
    b_r = ax_top.bar(x_ent + 0.5*w, r_test, w, yerr=r_test_sd, capsize=3, color="#9333ea", edgecolor="#581c87", linewidth=0.6, label="Repaired 5,472 -> Test592 (5 seeds)", error_kw={"ecolor": "#374151"})
    b_ur = ax_top.bar(x_ent + 1.5*w, u_real, w, yerr=u_real_sd, capsize=3, color="#d97706", edgecolor="#78350f", linewidth=0.6, label="Unrepaired 5,472 -> Real92 (0% synth, 5 seeds)", error_kw={"ecolor": "#374151"})

    for bars, sds, is_real in [(b_c, c_test_sd, False), (b_u, u_test_sd, False), (b_r, r_test_sd, False), (b_ur, u_real_sd, True)]:
        for idx, (bar, sd) in enumerate(zip(bars, sds)):
            h = bar.get_height()
            if is_real and ent_order[idx] in ("PRIORITY", "QUALITY"):
                g_tag = "gold=0" if ent_order[idx] == "PRIORITY" else "gold=1"
                ax_top.text(bar.get_x() + bar.get_width()/2 + 0.03, 4.0, f"N/A\n({g_tag})", ha="center", va="bottom", color="#92400e", fontsize=7.2, fontweight="bold",
                            bbox=dict(boxstyle="round,pad=0.15", facecolor="#fef3c7", edgecolor="#f59e0b", linewidth=0.6))
            else:
                y_pos = min(h + sd + 2.0, 142.0)
                ax_top.text(bar.get_x() + bar.get_width()/2, y_pos, f"{h:.1f}", ha="center", va="bottom", color="#111827", fontsize=7.6, fontweight="bold")

    ax_top.set_xticks(x_ent)
    ax_top.set_xticklabels(ent_display, fontweight="bold", fontsize=9.0)
    ax_top.set_ylim(0, 156)
    ax_top.set_ylabel("Exact-Span F1 (%)")
    ax_top.set_title("NER Entity F1 Under 7,500-Step Converged 5-Seed Schedule (patience=0; Seeds 42, 123, 7, 100, 2024)\nTop: Per-Class Test592 vs. Non-Synthetic Real92 (Sparse gold<5 Classes Marked N/A)", fontsize=10.6, fontweight="bold")
    ax_top.legend(loc="upper center", ncol=2, frameon=True, facecolor="#f9fafb", edgecolor="#d1d5db", labelcolor="#111827", fontsize=8.5)
    ax_top.grid(axis="y", color="#d1d5db", linestyle="--", alpha=0.7)

    bot_labels = [
        "Clean\nTest592", "Unrep.\nTest592", "Repaired\nTest592",
        "Clean\nReal92", "Unrep.\nReal92", "Repaired\nReal92",
        "Clean\nKaraf120", "Unrep.\nKaraf120", "Repaired\nKaraf120",
    ]
    bot_means = [
        clean_blk["test_summary"]["ents_f_mean"] * 100,
        unrep_blk["test_summary"]["ents_f_mean"] * 100,
        aug_blk["test_summary"]["ents_f_mean"] * 100,
        clean_blk["real_formal_92_summary"]["ents_f_mean"] * 100,
        unrep_blk["real_formal_92_summary"]["ents_f_mean"] * 100,
        aug_blk["real_formal_92_summary"]["ents_f_mean"] * 100,
        clean_blk["karaf_ood_120_summary"]["ents_f_mean"] * 100,
        unrep_blk["karaf_ood_120_summary"]["ents_f_mean"] * 100,
        aug_blk["karaf_ood_120_summary"]["ents_f_mean"] * 100,
    ]
    bot_sds = [
        clean_blk["test_summary"]["ents_f_sd"] * 100,
        unrep_blk["test_summary"]["ents_f_sd"] * 100,
        aug_blk["test_summary"]["ents_f_sd"] * 100,
        clean_blk["real_formal_92_summary"]["ents_f_sd"] * 100,
        unrep_blk["real_formal_92_summary"]["ents_f_sd"] * 100,
        aug_blk["real_formal_92_summary"]["ents_f_sd"] * 100,
        clean_blk["karaf_ood_120_summary"]["ents_f_sd"] * 100,
        unrep_blk["karaf_ood_120_summary"]["ents_f_sd"] * 100,
        aug_blk["karaf_ood_120_summary"]["ents_f_sd"] * 100,
    ]
    bot_colors = ["#0284c7", "#4f46e5", "#9333ea", "#059669", "#d97706", "#7c3aed", "#dc2626", "#ea580c", "#db2777"]
    xb = np.arange(len(bot_labels))
    bars_b = ax_bot.bar(xb, bot_means, width=0.58, yerr=bot_sds, capsize=4, color=bot_colors, edgecolor="#1f2937", linewidth=0.6, error_kw={"ecolor": "#374151"})
    for bar, m, s in zip(bars_b, bot_means, bot_sds):
        ax_bot.text(bar.get_x() + bar.get_width()/2, min(m + s + 2.5, 118.0), f"{m:.1f}±{s:.1f}%", ha="center", va="bottom", color="#111827", fontsize=8.0, fontweight="bold")
    ax_bot.set_xticks(xb)
    ax_bot.set_xticklabels(bot_labels, fontsize=8.8)
    ax_bot.set_ylim(0, 128)
    ax_bot.set_ylabel("Micro Span F1 (%)")
    ax_bot.set_title("Bottom: 5-Seed Corpus Micro F1 Across Benchmarks (5/5 Converged per Variant; Welch Two-Sided p >= 0.16 Across All Karaf120 Pairs)", fontsize=10.0, fontweight="bold")
    ax_bot.grid(axis="y", color="#d1d5db", linestyle="--", alpha=0.7)

    fig.tight_layout(pad=2.0)
    fig.savefig(os.path.join(out_dir, "Fig7_NER_Performance_By_Entity.png"), dpi=220, facecolor="#ffffff")
    fig.savefig(os.path.join(out_dir, "ner_f1_by_entity.png"), dpi=200, facecolor="#ffffff")
    plt.close(fig)

    # Light print-ready Fig 5 rendered verbatim from e2e_reproducible_results.json (REQ-001 worked example)
    e2e_json_path = os.path.join(out_dir, "e2e_reproducible_results.json")
    if os.path.exists(e2e_json_path):
        with open(e2e_json_path, "r", encoding="utf-8") as f:
            e2e_full = json.load(f)
        req001 = next((g["requirements"][0] for g in e2e_full["requirement_groups"] if g["group_id"] == "REQ-001"), e2e_full["requirement_groups"][0]["requirements"][0])
        fig, ax = plt.subplots(figsize=(12.2, 6.2), facecolor="#ffffff")
        ax.set_facecolor("#ffffff")
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis("off")

        ax.text(50, 94.5, "SUTRAVA Reproducible E2E Transformation Flow (e2e_reproducible_results.json — REQ-001)",
                ha="center", va="center", color="#111827", fontsize=12.5, fontweight="bold")

        def draw_box(x, y, bw, bh, title, body, fc, ec, title_col="#1d4ed8"):
            from matplotlib.patches import FancyBboxPatch
            p = FancyBboxPatch((x, y), bw, bh, boxstyle="round,pad=1.2,rounding_size=2.0", facecolor=fc, edgecolor=ec, linewidth=1.8)
            ax.add_patch(p)
            ax.text(x + bw/2, y + bh - 4.2, title, ha="center", va="top", color=title_col, fontsize=10.2, fontweight="bold")
            ax.text(x + bw/2, y + bh/2 - 2.5, body, ha="center", va="center", color="#111827", fontsize=9.2, linespacing=1.4)

        draw_box(5, 67, 90, 18,
                 f"1. Raw Stakeholder Input  (DistilBERT P(Req) = {req001['confidence']:.4f}, Detected 6 / 10 Sentences)",
                 f"\"{req001['sentence']}\"",
                 "#eff6ff", "#2563eb", "#1e40af")

        ents = req001["entities"]
        feat_str = ", ".join(ents.get("features", [])) or "None"
        cons_str = ", ".join(ents.get("constraints", [])) or "None"
        act_str = ", ".join(ents.get("actors", [])) or "None (None predicted)"
        actn_str = ", ".join(ents.get("actions", [])) or "None"
        draw_box(5, 39, 42, 20,
                 "2. Extracted NER Spans (Unrepaired Seed 42)",
                 f"ACTOR: {act_str}\nACTION: {actn_str}\nFEATURE: {feat_str}\nCONDITION/CONSTRAINT: {cons_str}",
                 "#f5f3ff", "#6366f1", "#4338ca")

        st = req001["structured"]["canonical_statement"]
        draw_box(53, 39, 42, 20,
                 "3. Deterministic Canonical Representation",
                 f"Type: {req001['requirement_type']}   |   Cluster: Login Page\nCanonical: \"{st}\"\n(Exact surface spans preserved; missing actor/action -> default slot)",
                 "#ecfdf5", "#10b981", "#047857")

        draw_box(5, 7, 90, 23,
                 "4. Deterministic Three-Layer Cascade Trace  (L1 Heuristic -> L2 Arbitration -> L3 30% Batch Guard)",
                 f"L1 Heuristic Score = {req001['priority_score']:.0f} (MEDIUM): time constraint 'under 2 seconds' (+2); mandatory 'need' (+1)\n"
                 f"L2 Arbitration Override -> HIGH: Business-critical 'login' + mandatory 'need' (arb_conf = {req001['domain_overrides']['confidence']:.2f})\n"
                 f"L3 Batch Guard (n=6, max(1, int(6*0.30))=1 HIGH slot) -> Demoted to {req001['priority']} (REQ-004 Compliance kept HIGH)",
                 "#fffbeb", "#d97706", "#b45309")

        for (x0, y0, x1, y1) in [(26, 66, 26, 60.5), (74, 66, 74, 60.5), (48.2, 49, 51.8, 49), (50, 38, 50, 31.5)]:
            ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color="#4b5563", lw=2.0))

        fig.tight_layout(pad=1.0)
        fig.savefig(os.path.join(out_dir, "Fig5_Canonical_Transformation.png"), dpi=220, facecolor="#ffffff")
        plt.close(fig)

    # Light print-ready Fig 9: ONLY the 3 Primary Reproducible System Runs (Historical 206 moved strictly to Appendix B)
    if repro_summary:
        kr = repro_summary["karaf_reproducible"]
        e2r = repro_summary["e2e_reproducible"]
        kr_n = kr["n_requirements"]
        e2_n = e2r["n_requirements"]
        stress_cnt = ablation["urgent_stress_18"]["full_fixed_3layer"]["counts"]
        cats = ["HIGH", "MEDIUM", "LOW"]
        s_kr = [kr["priority_counts"][c] / kr_n * 100 for c in cats]
        s_e2 = [e2r["priority_counts"][c] / e2_n * 100 for c in cats]
        s_st = [stress_cnt[c] / 18 * 100 for c in cats]

        fig, ax = plt.subplots(figsize=(10.6, 6.0), facecolor="#ffffff")
        ax.set_facecolor("#ffffff")
        ax.tick_params(colors="#111827")
        ax.xaxis.label.set_color("#111827")
        ax.yaxis.label.set_color("#111827")
        ax.title.set_color("#111827")
        for sp in ax.spines.values():
            sp.set_color("#9ca3af")
        xc = np.arange(len(cats))
        bw = 0.24
        b1 = ax.bar(xc - bw, s_kr, bw, color="#0284c7", edgecolor="#1e3a8a", linewidth=0.6, zorder=3, label=f"Karaf Reproducible Patched (n={kr_n:,}; 0 guard demotions)")
        b2 = ax.bar(xc, s_e2, bw, color="#16a34a", edgecolor="#14532d", linewidth=0.6, zorder=3, label=f"Worked E2E Reproducible Batch (n={e2_n}; <=30% cap active)")
        b3 = ax.bar(xc + bw, s_st, bw, color="#9333ea", edgecolor="#581c87", linewidth=0.6, zorder=3, label="Urgent Stress Batch (n=18; <=30% cap active)")
        ax.axhline(30.0, color="#dc2626", linestyle="--", lw=1.6, zorder=2, label="30% HIGH Batch Cap Threshold")
        for bars in (b1, b2, b3):
            for bar in bars:
                h = bar.get_height()
                if 25.0 <= h <= 30.5:
                    # Place inside top of bar so label never crosses the 30% red dashed line
                    ax.text(bar.get_x() + bar.get_width()/2, h - 2.6, f"{h:.1f}%", ha="center", va="top", color="#ffffff", fontsize=8.8, fontweight="bold", zorder=5)
                else:
                    ax.text(bar.get_x() + bar.get_width()/2, h + 1.2, f"{h:.1f}%", ha="center", va="bottom", color="#111827", fontsize=8.8, fontweight="bold", zorder=5)
        ax.set_xticks(xc)
        ax.set_xticklabels(cats, fontweight="bold", fontsize=10.5)
        ax.set_ylim(0, 84)
        ax.set_ylabel("Percentage (%)")
        ax.set_title("Priority Distributions Across SUTRAVA Fixed Three-Layer Cascade\n(Bot-Filtered Reproducible Karaf Run vs. Worked E2E and Urgent Stress Batches)", fontsize=11.0, fontweight="bold")
        ax.legend(loc="upper left", frameon=True, facecolor="#f9fafb", edgecolor="#d1d5db", labelcolor="#111827", fontsize=8.6)
        ax.grid(axis="y", color="#d1d5db", linestyle="--", alpha=0.7, zorder=1)
        fig.tight_layout()
        fig.savefig(os.path.join(out_dir, "Fig9_Priority_Distribution_Comparison.jpeg"), dpi=220, facecolor="#ffffff")
        plt.close(fig)

    # 5. Rebuild metrics_all.json & metrics_report.md cleanly
    metrics_all = {
        "provenance": {
            "git_commit": commit_hash,
            "seeds": {"classifier": 42, "classical_cv": 42, "ner_archived": 42, "ner_multiseed": ner_multiseed["seeds"]},
            "run_dates": {
                "pipeline_and_karaf_v1": "2026-09-07",
                "gemini_baseline": "2026-09-07",
                "ner_archived_single_run": "2026-09-09",
                "classifier_48_12_retrain": "2026-12-09",
                "fixed_cascade_and_3seed_baseline": "2026-12-10",
                "ner_5seed_unrepaired_ablation_and_reproducible_karaf_e2e": "2026-12-13",
            },
        },
        "classifier": {
            "source": "model/output/classifier_metrics.json",
            "n_samples": 100,
            "selection_protocol": clf_metrics["selection_protocol"],
            "accuracy": clf_metrics["accuracy"],
            "precision": clf_metrics["precision_binary_or_pos"],
            "recall": clf_metrics["recall_binary_or_pos"],
            "f1": clf_metrics["f1_binary"],
            "roc_auc": roc_auc_val,
            "average_precision": ap_val,
            "confusion_matrix": cm.tolist(),
            "wilson_95ci_accuracy": [round(acc_lo, 4), round(acc_hi, 4)],
        },
        "classical_baselines_5fold_cv": {
            "source": "model/evaluation/reproduce_classical_cv_and_mcnemar.py",
            "n_samples": 100,
            "models": classical_baselines,
            "mcnemar_vs_best_classical": {
                "comparator": "TF-IDF + Multinomial Naive Bayes",
                "both_correct": both_ok,
                "distilbert_only": db_only,
                "mnb_only": mnb_only,
                "both_wrong": both_err,
                "exact_two_sided_p": round(p_mcnemar, 6),
            },
        },
        "llm_baseline": {
            "source": "model/output/gemini_baseline_results.json",
            "model": gemini_data["model"],
            "n_samples": gemini_data["dataset_size"],
            "accuracy": gemini_data["metrics"]["accuracy"],
            "precision": gemini_data["metrics"]["precision"],
            "recall": gemini_data["metrics"]["recall"],
            "f1": gemini_data["metrics"]["f1"],
        },
        "ner_archived_single_run": {
            "source": "model/output/ner_metrics.json",
            "run_date": "2026-09-09",
            "seed": 42,
            "n_docs": ner_metrics.get("n_docs", 592),
            "ents_p": ner_metrics["ents_p"],
            "ents_r": ner_metrics["ents_r"],
            "ents_f": ner_metrics["ents_f"],
        },
        "ner_converged_7500step_token_balanced_accuracy": ner_metrics["token_balanced_accuracy"],
        "ner_multiseed_7500step": {
            "source": "model/output/ner_multiseed_metrics.json",
            "run_date": "2026-12-13",
            "max_steps": 7500,
            "n_seeds": ner_multiseed["n_seeds"],
            "seeds": ner_multiseed["seeds"],
            "clean_4722": {
                "test592_micro_f1_mean": clean_blk["test_summary"]["ents_f_mean"],
                "test592_micro_f1_sd": clean_blk["test_summary"]["ents_f_sd"],
                "real92_micro_f1_mean": clean_blk["real_formal_92_summary"]["ents_f_mean"],
                "real92_micro_f1_sd": clean_blk["real_formal_92_summary"]["ents_f_sd"],
                "karaf120_micro_f1_mean": clean_blk["karaf_ood_120_summary"]["ents_f_mean"],
                "karaf120_micro_f1_sd": clean_blk["karaf_ood_120_summary"]["ents_f_sd"],
            },
            "unrepaired_merged_5472": {
                "test592_micro_f1_mean": unrep_blk["test_summary"]["ents_f_mean"],
                "test592_micro_f1_sd": unrep_blk["test_summary"]["ents_f_sd"],
                "real92_micro_f1_mean": unrep_blk["real_formal_92_summary"]["ents_f_mean"],
                "real92_micro_f1_sd": unrep_blk["real_formal_92_summary"]["ents_f_sd"],
                "karaf120_micro_f1_mean": unrep_blk["karaf_ood_120_summary"]["ents_f_mean"],
                "karaf120_micro_f1_sd": unrep_blk["karaf_ood_120_summary"]["ents_f_sd"],
            },
            "repaired_merged_5472": {
                "test592_micro_f1_mean": aug_blk["test_summary"]["ents_f_mean"],
                "test592_micro_f1_sd": aug_blk["test_summary"]["ents_f_sd"],
                "real92_micro_f1_mean": aug_blk["real_formal_92_summary"]["ents_f_mean"],
                "real92_micro_f1_sd": aug_blk["real_formal_92_summary"]["ents_f_sd"],
                "karaf120_micro_f1_mean": aug_blk["karaf_ood_120_summary"]["ents_f_mean"],
                "karaf120_micro_f1_sd": aug_blk["karaf_ood_120_summary"]["ents_f_sd"],
            },
            "welch_tests": ner_multiseed.get("welch_tests", {}),
        },
        "model_manifest_source": "model/output/model_manifest.json",
        "reproducible_karaf_and_e2e": repro_summary,
        "karaf_single_author_audits": audits_summary,
        "prioritization_fixed_cascade_ablation": ablation,
    }
    with open(os.path.join(out_dir, "metrics_all.json"), "w", encoding="utf-8") as f:
        json.dump(metrics_all, f, indent=2)

    md_lines = [
        "# SUTRAVA Consolidated Evaluation Metrics Report",
        "",
        "## Provenance",
        f"- **Git Commit (HEAD):** `{commit_hash}`",
        f"- **Seeds:** Classifier & 5-fold CV = `42`; Archived NER = `42`; Multi-seed NER = `{ner_multiseed['seeds']}` (`max_steps = 7,500`)",
        "- **Run Dates:**",
        "  - Original pipeline, Karaf Jira case study & Gemini baseline: `2026-09-07`",
        "  - Archived single-run Linux NER (`n=592` docs): `2026-09-09`",
        "  - Clean `48/12` split DistilBERT retrain (`n=100` test): `2026-12-09`",
        "  - Fixed 3-layer cascade ablation (`n=206` historical + `n=18` stress): `2026-12-10`",
        "  - 5-seed NER + Unrepaired Merged 5,472 ablation + Reproducible patched Karaf & E2E pipeline: `2026-12-13`",
        "",
        "## 1. Requirement Detection (`n=100` Test Set)",
        "| Model | Protocol | Accuracy | Precision | Recall | F1 | Additional |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :--- |",
        f"| **DistilBERT (Ours)** | `48/12` split -> untouched test | {clf_metrics['accuracy']:.4f} | {clf_metrics['precision_binary_or_pos']:.4f} | {clf_metrics['recall_binary_or_pos']:.4f} | {clf_metrics['f1_binary']:.4f} | ROC-AUC = `{roc_auc_val:.4f}`, AP = `{ap_val:.4f}` |",
        f"| **TF-IDF + MNB** | 5-fold CV inside `test.csv` | {classical_baselines['tfidf_mnb']['accuracy_mean']:.4f} ± {classical_baselines['tfidf_mnb']['accuracy_sd']:.4f} | {classical_baselines['tfidf_mnb']['precision_mean']:.4f} ± {classical_baselines['tfidf_mnb']['precision_sd']:.4f} | {classical_baselines['tfidf_mnb']['recall_mean']:.4f} ± {classical_baselines['tfidf_mnb']['recall_sd']:.4f} | {classical_baselines['tfidf_mnb']['f1_mean']:.4f} ± {classical_baselines['tfidf_mnb']['f1_sd']:.4f} | McNemar vs DistilBERT exact `p={p_mcnemar:.4f}` |",
        f"| **TF-IDF + Logistic Regression** | 5-fold CV inside `test.csv` | {classical_baselines['tfidf_logreg']['accuracy_mean']:.4f} ± {classical_baselines['tfidf_logreg']['accuracy_sd']:.4f} | {classical_baselines['tfidf_logreg']['precision_mean']:.4f} ± {classical_baselines['tfidf_logreg']['precision_sd']:.4f} | {classical_baselines['tfidf_logreg']['recall_mean']:.4f} ± {classical_baselines['tfidf_logreg']['recall_sd']:.4f} | {classical_baselines['tfidf_logreg']['f1_mean']:.4f} ± {classical_baselines['tfidf_logreg']['f1_sd']:.4f} | Identical OOF predictions to LinearSVC |",
        f"| **TF-IDF + LinearSVC** | 5-fold CV inside `test.csv` | {classical_baselines['tfidf_linearsvc']['accuracy_mean']:.4f} ± {classical_baselines['tfidf_linearsvc']['accuracy_sd']:.4f} | {classical_baselines['tfidf_linearsvc']['precision_mean']:.4f} ± {classical_baselines['tfidf_linearsvc']['precision_sd']:.4f} | {classical_baselines['tfidf_linearsvc']['recall_mean']:.4f} ± {classical_baselines['tfidf_linearsvc']['recall_sd']:.4f} | {classical_baselines['tfidf_linearsvc']['f1_mean']:.4f} ± {classical_baselines['tfidf_linearsvc']['f1_sd']:.4f} | Identical OOF predictions to LogReg |",
        f"| **Gemini 3.1 Flash Lite** | Zero-shot prompt | {gemini_data['metrics']['accuracy']:.4f} | {gemini_data['metrics']['precision']:.4f} | {gemini_data['metrics']['recall']:.4f} | {gemini_data['metrics']['f1']:.4f} | Source: `gemini_baseline_results.json` |",
        "",
        "## 2. Named Entity Recognition (`max_steps = 7,500`, `n = 5` Seeds `{42, 123, 7, 100, 2024}`)",
        f"- **Clean Split (`4,722` train, 5/5 converged):** Test592 micro F1 = **{clean_blk['test_summary']['ents_f_mean']:.4f} ± {clean_blk['test_summary']['ents_f_sd']:.4f}** (macro `{clean_blk['test_summary']['macro_class_f_mean']:.4f}`) | Real/Formal (`n=92`, `0%` synth) = **{clean_blk['real_formal_92_summary']['ents_f_mean']:.4f} ± {clean_blk['real_formal_92_summary']['ents_f_sd']:.4f}** | Karaf OOD (`n=120`) = **{clean_blk['karaf_ood_120_summary']['ents_f_mean']:.4f} ± {clean_blk['karaf_ood_120_summary']['ents_f_sd']:.4f}**",
        f"- **Unrepaired Merged Split (`5,472` train = +250 noisy + 500 unrepaired boundary, 5/5 converged):** Test592 micro F1 = **{unrep_blk['test_summary']['ents_f_mean']:.4f} ± {unrep_blk['test_summary']['ents_f_sd']:.4f}** (macro `{unrep_blk['test_summary']['macro_class_f_mean']:.4f}`) | Real/Formal (`n=92`) = **{unrep_blk['real_formal_92_summary']['ents_f_mean']:.4f} ± {unrep_blk['real_formal_92_summary']['ents_f_sd']:.4f}** | Karaf OOD (`n=120`) = **{unrep_blk['karaf_ood_120_summary']['ents_f_mean']:.4f} ± {unrep_blk['karaf_ood_120_summary']['ents_f_sd']:.4f}**",
        f"- **Repaired Merged Split (`5,472` train, 5/5 converged, `patience=0`):** Test592 micro F1 = **{aug_blk['test_summary']['ents_f_mean']:.4f} ± {aug_blk['test_summary']['ents_f_sd']:.4f}** (macro `{aug_blk['test_summary']['macro_class_f_mean']:.4f}`) | Real/Formal (`n=92`) = **{aug_blk['real_formal_92_summary']['ents_f_mean']:.4f} ± {aug_blk['real_formal_92_summary']['ents_f_sd']:.4f}** | Karaf OOD (`n=120`) = **{aug_blk['karaf_ood_120_summary']['ents_f_mean']:.4f} ± {aug_blk['karaf_ood_120_summary']['ents_f_sd']:.4f}**",
        f"- **Archived Single-Run Linux Checkpoint (`2026-09-09`, step `1,400`, seed `42`):** Span micro F1 = `{ner_metrics['ents_f']:.4f}` (`P={ner_metrics['ents_p']:.4f}`, `R={ner_metrics['ents_r']:.4f}`).",
        f"- **Token-Level Operating Point (`7,500`-step Unrepaired Merged `seed=42`, `confusion_matrix_ner_token.csv`):** Token Accuracy = **`{tok_acc:.4f}`** (`{correct_tok:,}/{total_tok:,}`); Macro Balanced Accuracy `(TPR + TNR)/2` = **`{macro_bacc:.4f}`** (weight manifest: `model/output/model_manifest.json`).",
        "",
        "## 3. Reproducible Patched Pipeline, Audits & Prioritization Ablation (`2026-12-13`)",
        f"- **Apache Karaf Reproducible Bot-Filtered & Deduplicated Run (`n={repro_summary['karaf_reproducible']['n_requirements']}` of `{repro_summary['dedup_input_sentences']}` unique inputs across 150 issues):** L1 only = `19 / 131 / 496`; Full Fixed 3-Layer = `46 / 154 / 446` (`7.1% HIGH`, `overrides=58`, `guard_demotions=0`, `unexplained_high=0`, `markup_hits=0`, `malformed_groups=0`, `silhouette=0.6629` across `44` multi-member clusters + `112` singletons).",
        f"- **Single-Author Karaf Audits (`karaf_audits_summary.json`):** Detection (`n=100`): `P=77.6%`, `R=96.7%`, `F1=0.8613`, `Acc=81.0%`; Cluster Purity (`10` clusters, `125` items): macro `87.3%` (cluster-bootstrap 95% CI `73.5%-98.0%`), micro `113/125 = 90.4%` (cluster-bootstrap 95% CI `79.0%-97.4%`); Priority Plausibility (`n=50`): `45/50 = 90.0%`.",
        f"- **Worked E2E Reproducible Batch (`n=6` detected of 10 sentences):** `1 / 3 / 2` (`guard_demotions=2`, enforcing `<=30%` cap on `int(6*0.30)=1` HIGH slot).",
        f"- **Urgent Synthetic Stress Batch (`n=18`):** L1 only = `0 / 14 / 4`; L1 + Arbitration (no guard) = `14 / 0 / 4`; Full Fixed 3-Layer = `5 / 9 / 4` (`overrides=14`, `guard_demotions=9`, `27.8% HIGH`, `unexplained_high=0`).",
        "",
    ]
    with open(os.path.join(out_dir, "metrics_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    print(f"DONE: commit={commit_hash}, clf_f1={clf_metrics['f1_binary']:.4f}, roc_auc={roc_auc_val:.4f}, ner_unrep_592={unrep_blk['test_summary']['ents_f_mean']:.4f}, ner_merged_592={aug_blk['test_summary']['ents_f_mean']:.4f}, ner_macro_bacc={macro_bacc:.4f}")


if __name__ == "__main__":
    main()
