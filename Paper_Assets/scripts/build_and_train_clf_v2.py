"""
build_and_train_clf_v2.py
=========================
Non-destructive isolated experiment in experiments_v2/ testing whether adding
real Apache Karaf hard negatives (status notes, raw code/XML snippets,
version metadata, forum logistics, and questions) + balanced real Karaf
positives improves wild-Jira detection precision without harming test.csv.

CRITICAL:
- NEVER modifies model/requirement_classifier/saved_model or any existing file.
- Verifies ZERO exact normalized overlap against train.csv, test.csv, and
  karaf_detection_eval_100.csv.
- Saves all added draft rows to CSV for mandatory manual user verification
  before any claim is copied into the manuscript.
"""

import json
import os
import re
import numpy as np
import pandas as pd
import torch
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    Trainer,
    TrainingArguments,
)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXP = os.path.join(ROOT, "experiments_v2")
DATA_DIR = os.path.join(EXP, "data")
RES_DIR = os.path.join(EXP, "results")
CLF_DIR = os.path.join(EXP, "classifier_v2")
for d in (DATA_DIR, RES_DIR, CLF_DIR):
    os.makedirs(d, exist_ok=True)

norm = lambda s: re.sub(r"\s+", " ", str(s).strip().lower())

# Curated REAL Karaf hard negatives (label=0) directly from karaf_reproducible_results.json (zero overlap checked below!)
HARD_NEG_SUBSTRS = [
    ("Not tested any other 4.3 versions.", "status_note"),
    ("Until 11.0.12 it was working fine.", "status_note"),
    ("I pushed fixed images.", "commit_status"),
    ("I use Oracle JDK 11.0.13.", "env_metadata"),
    ("I just tried with Karaf 4.5.0-SNAPSHOT (built on main ).", "test_status"),
    ("I just tried on Karaf 4.4.0-SNAPSHOT, and not exception in the log.", "test_status"),
    ("Tested with Karaf 4.3.5/JDK11, no problem, no exception in the log.", "test_status"),
    ("I did only pure HTTP proxy.", "user_reply"),
    ("4.2.10, 4.2.11 and 4.3.0 AFAIR.", "version_list"),
    ("Issue(s): 1.", "metadata_fragment"),
    ("I will include in a 4.4.9.", "release_status"),
    ("Hi, I have installed Apache karaf 4.4.6 .", "greeting_env"),
    ("I'm closing this Jira as it works for me on Karaf 4.4.5-SNAPSHOT.", "closure_status"),
    ("Hi I just checked with the JpaExample from Karaf 4.2.x and it works without problem.", "test_status"),
    ("Hi [vassilz], Yes, this question should be sent to mailinglist.", "forum_logistics"),
    ("Hi [vassilz], To be able to post directly on nabble forum, you need to register first.", "forum_logistics"),
    ("And your reply will be availble from nabble forum as well.", "forum_logistics"),
    ("FYI: it's what we had before but we changed that as Jetty and servlet api is provided by Pax Web.", "fyi_context"),
    ("I tried to log:set TRACE but it still gives no further information.", "troubleshooting_note"),
    ("Can you share the pom.xml you are using to create the distribution ?", "question"),
    ("Does it mean that it worked with Karaf 4.2.9 ?", "question"),
    ("We also cannot find any related issues or releases?", "question"),
    ('This issue is set to Done but there is no "fix version"?', "question"),
    ("See: Question: When the upgrade is available in Karaf?", "question"),
    ("On which version ,the log thread has been fixed?", "question"),
    ("Should REST and WAB contexts be adjusted in order to work together ?", "question"),
    ("I can confirm that the login with ecdsa keys is possible with Karaf 4.4.5 Thanks.", "confirmation_thanks"),
    ("[jbonofre] I pushed it to docker hub, you might pull it like (named it karaf instead of test).", "docker_chatter"),
    ("[jbonofre] This issue is not resolved, pull request was closed without merging.", "pr_status"),
    ("assemblies/features/framework/src/main/feature/feature.xml: <bundle start-level=", "xml_code_snippet"),
    ("shell/ssh/src/main/java/org/apache/karaf/shell/ssh/ShellFactoryImpl.java:", "java_code_snippet"),
    ("o.a.k.management.internal.Activator.doStart 195 - Can't init JMXConnectorServer:", "raw_log_line"),
    ("karaf version - 4.3.5 and 4.3.6 java version - openjdk 11.0.13", "env_metadata"),
    ("@jbonofre would you please go ahead and merge to main and 4.4.x branch", "merge_ping"),
    ("I recommend 4.2.11 as we also did couple of fixes in log: shell commands.", "advice_chatter"),
]

# Balanced REAL Karaf positive requirements / bug fixes (label=1) directly from karaf_reproducible_results.json
POS_SUBSTRS = [
    ("Upgrade to CXF 3.6.5.", "dep_upgrade"),
    ("Upgrade to CXF 3.5.5.", "dep_upgrade"),
    ("Upgrade to OSGi R8.", "dep_upgrade"),
    ("Upgrade to Felix SCR 2.2.12.", "dep_upgrade"),
    ("Upgrade to Felix WebConsole 4.7.0.", "dep_upgrade"),
    ("Upgrade to Felix Framework 7.0.4.", "dep_upgrade"),
    ("Add support for JDK 20.", "feature_req"),
    ("We should update target to v4.4.9.", "task_req"),
    ("The default should be at least 2.", "config_req"),
    ("Remove karaf.specs.", "task_req"),
    ("Upgrade to Apache POM 28.", "dep_upgrade"),
    ("Upgrade to maven wagon 3.5.2.", "dep_upgrade"),
    ("Upgrade to Pax Logging 1.11.12.", "dep_upgrade"),
    ("Upgrade to Pax URL 2.6.16.", "dep_upgrade"),
    ("Upgrade to commons-lang3 3.14.0.", "dep_upgrade"),
    ("Upgrade to commons-logging 1.3.4.", "dep_upgrade"),
    ("Upgrade to commons-io 2.10.0.", "dep_upgrade"),
    ("Upgrade to Spring 5.3.6.", "dep_upgrade"),
    ("Upgrade to Spring Security 5.6.1.", "dep_upgrade"),
    ("Upgrade to Aries SpiFly 1.3.5.", "dep_upgrade"),
    ("Upgrade to prometheus 0.11.0.", "dep_upgrade"),
    ("Upgrade to ActiveMQ 5.17.3.", "dep_upgrade"),
    ("Upgrade to Jetty 10 and Pax Web 9.", "dep_upgrade"),
    ("Upgrade to Pax Web 8.0.30.", "dep_upgrade"),
    ("Upgrade to jline 3.21.0.", "dep_upgrade"),
    ("Upgrade to jansi 2.4.2.", "dep_upgrade"),
    ("Support for WebSocket proxy.", "feature_req"),
    ("remove non-reproducible timestamp.", "task_req"),
    ("Enable/disable log:tail command.", "feature_req"),
    ("Hello, We need to make log:tail parametrized", "feature_req"),
    ("Karaf client idle timeout doesn't work if longer than 60s", "bug_req"),
    ("Hibernate Core 5.4.32.Final issue resulting in no database connection.", "bug_req"),
    ("jdk.net package is not exposed.", "bug_req"),
    ("Upgrade to lucene 9.5.0.", "dep_upgrade"),
    ("Upgrade to easymock 5.4.0.", "dep_upgrade"),
]


class SimpleDS(torch.utils.data.Dataset):
    def __init__(self, enc, labels):
        self.enc = enc
        self.labels = [int(x) for x in labels]

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        item = {k: torch.tensor(v[idx]) for k, v in self.enc.items()}
        item["labels"] = torch.tensor(self.labels[idx])
        return item


def eval_model(model_path, df_test, label_col, device):
    tok = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
    mdl = AutoModelForSequenceClassification.from_pretrained(model_path, local_files_only=True).to(device)
    mdl.eval()
    probs = []
    texts = df_test["sentence"].tolist()
    with torch.no_grad():
        for i in range(0, len(texts), 32):
            enc = tok(texts[i:i+32], padding=True, truncation=True, max_length=128, return_tensors="pt").to(device)
            logits = mdl(**enc).logits
            p1 = torch.softmax(logits, dim=-1)[:, 1].cpu().numpy()
            probs.extend(p1.tolist())
    probs = np.array(probs)
    preds = (probs >= 0.5).astype(int)
    y = df_test[label_col].values.astype(int)
    tp = int(((preds == 1) & (y == 1)).sum())
    fp = int(((preds == 1) & (y == 0)).sum())
    tn = int(((preds == 0) & (y == 0)).sum())
    fn = int(((preds == 0) & (y == 1)).sum())
    return {
        "accuracy": float(accuracy_score(y, preds)),
        "precision": float(precision_score(y, preds, zero_division=0)),
        "recall": float(recall_score(y, preds, zero_division=0)),
        "f1": float(f1_score(y, preds, zero_division=0)),
        "roc_auc": float(roc_auc_score(y, probs)),
        "tp": tp, "fp": fp, "tn": tn, "fn": fn,
        "prob_min": float(probs.min()),
        "prob_median": float(np.median(probs)),
        "prob_max": float(probs.max()),
    }


def main():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("Device:", device)

    kd = json.load(open(os.path.join(ROOT, "model", "output", "karaf_reproducible_results.json"), encoding="utf-8"))
    all_646 = list(dict.fromkeys(r["sentence"].strip() for g in kd["requirement_groups"] for r in g["requirements"] if r.get("sentence")))

    tr_orig = pd.read_csv(os.path.join(ROOT, "model", "data", "requirement_classification", "train.csv"))
    te_orig = pd.read_csv(os.path.join(ROOT, "model", "data", "requirement_classification", "test.csv"))
    d100 = pd.read_csv(os.path.join(ROOT, "model", "output", "karaf_detection_eval_100.csv"))

    forbidden = set(norm(s) for s in tr_orig["sentence"]) | set(norm(s) for s in te_orig["sentence"]) | set(norm(s) for s in d100["sentence"])

    added_rows = []
    seen = set()
    for lbl, pool in [(0, HARD_NEG_SUBSTRS), (1, POS_SUBSTRS)]:
        for sub, cat in pool:
            match = next((s for s in all_646 if sub.lower() in s.lower() and norm(s) not in forbidden and norm(s) not in seen), None)
            if match:
                seen.add(norm(match))
                added_rows.append({"sentence": match, "label": lbl, "category": cat, "source": "karaf_disjoint_draft_needs_manual_verification"})

    aug_df = pd.DataFrame(added_rows)
    aug_csv = os.path.join(DATA_DIR, "hard_negatives_and_positives_for_manual_review.csv")
    aug_df.to_csv(aug_csv, index=False)
    # Hard leakage assertion!
    assert all(norm(s) not in set(norm(x) for x in te_orig["sentence"]) for s in aug_df["sentence"])
    assert all(norm(s) not in set(norm(x) for x in d100["sentence"]) for s in aug_df["sentence"])
    print(f"Collected {len(aug_df)} strictly disjoint real Karaf rows: {aug_df['label'].value_counts().to_dict()}")

    # Baseline evaluation (existing saved_model, UNTOUCHED)
    base_dir = os.path.join(ROOT, "model", "requirement_classifier", "saved_model")
    base_test = eval_model(base_dir, te_orig, "label", device)
    base_d100 = eval_model(base_dir, d100, "gold_is_requirement", device)
    print("BASELINE saved_model | test.csv:", base_test)
    print("BASELINE saved_model | karaf_100:", base_d100)

    # Combined train_v2 = train.csv (60) + disjoint Karaf rows (draft)
    tr_v2 = pd.concat([tr_orig[["sentence", "label"]], aug_df[["sentence", "label"]]], ignore_index=True)
    tr_v2.to_csv(os.path.join(DATA_DIR, "train_v2.csv"), index=False)

    X_tr, X_val, y_tr, y_val = train_test_split(
        tr_v2["sentence"].tolist(), tr_v2["label"].values.astype(int),
        test_size=0.2, stratify=tr_v2["label"].values.astype(int), random_state=42
    )
    tok = AutoTokenizer.from_pretrained("distilbert-base-uncased", local_files_only=True)
    mdl = AutoModelForSequenceClassification.from_pretrained("distilbert-base-uncased", num_labels=2, local_files_only=True)
    ds_tr = SimpleDS(tok(X_tr, truncation=True, padding=True, max_length=128), y_tr)
    ds_val = SimpleDS(tok(X_val, truncation=True, padding=True, max_length=128), y_val)

    def compute_metrics(eval_pred):
        logits, labels = eval_pred
        preds = np.argmax(logits, axis=-1)
        return {
            "accuracy": accuracy_score(labels, preds),
            "precision": precision_score(labels, preds, zero_division=0),
            "recall": recall_score(labels, preds, zero_division=0),
            "f1": f1_score(labels, preds, zero_division=0),
        }

    args = TrainingArguments(
        output_dir=os.path.join(CLF_DIR, "checkpoints"),
        num_train_epochs=6,
        per_device_train_batch_size=16,
        per_device_eval_batch_size=16,
        learning_rate=2e-5,
        warmup_ratio=0.1,
        weight_decay=0.01,
        eval_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
        metric_for_best_model="f1",
        greater_is_better=True,
        save_total_limit=1,
        seed=42,
        report_to="none",
        logging_strategy="epoch",
    )
    trainer = Trainer(
        model=mdl, args=args, train_dataset=ds_tr, eval_dataset=ds_val,
        compute_metrics=compute_metrics,
    )
    trainer.train()
    best_out = os.path.join(CLF_DIR, "saved_model_v2")
    trainer.save_model(best_out)
    tok.save_pretrained(best_out)

    v2_test = eval_model(best_out, te_orig, "label", device)
    v2_d100 = eval_model(best_out, d100, "gold_is_requirement", device)
    print("\nDISTILBERT v2 | test.csv:", v2_test)
    print("DISTILBERT v2 | karaf_100:", v2_d100)

    out_json = {
        "note": "Isolated experiments_v2 run (existing saved_model & paper UNTOUCHED). Added Karaf training rows are draft labels saved in data/hard_negatives_and_positives_for_manual_review.csv for user verification.",
        "n_train_orig": int(len(tr_orig)),
        "n_added_karaf_neg": int((aug_df["label"] == 0).sum()),
        "n_added_karaf_pos": int((aug_df["label"] == 1).sum()),
        "n_train_v2": int(len(tr_v2)),
        "n_internal_train": int(len(X_tr)),
        "n_internal_val": int(len(X_val)),
        "baseline_saved_model": {"test_csv_100": base_test, "karaf_detection_eval_100": base_d100},
        "distilbert_v2": {"test_csv_100": v2_test, "karaf_detection_eval_100": v2_d100},
    }
    res_path = os.path.join(RES_DIR, "classifier_v2_comparison.json")
    with open(res_path, "w", encoding="utf-8") as f:
        json.dump(out_json, f, indent=2)
    print("Saved comparison JSON:", res_path)


if __name__ == "__main__":
    main()
