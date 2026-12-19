"""
reproduce_classical_cv_and_mcnemar.py
====================================
Reproduces Table 4's baselines and exact two-sided McNemar tests against
DistilBERT (from model/output/classifier_predictions.csv) under:

1. Matched protocol (PRIMARY):
   - TF-IDF (LR, LinearSVC, MultinomialNB) fitted on train.csv (60) and on
     DistilBERT's exact 48-row stratified internal split (seed 42).
   - Frozen SBERT (all-MiniLM-L6-v2) + LogisticRegression fitted on the same
     60-row and 48-row splits.
   - Reports ROC AUC and oracle best-threshold F1 for every continuous-score
     model alongside default-threshold metrics.
2. In-test 5-fold CV (SECONDARY REFERENCE): stratified 5-fold CV inside
   test.csv (seed 42), giving TF-IDF models in-distribution Karaf vocab.
"""

import json
import math
import os
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC


def mcnemar_exact(y_true, pred_a, pred_b):
    both_ok = int(((pred_a == y_true) & (pred_b == y_true)).sum())
    a_only = int(((pred_a == y_true) & (pred_b != y_true)).sum())
    b_only = int(((pred_a != y_true) & (pred_b == y_true)).sum())
    both_err = int(((pred_a != y_true) & (pred_b != y_true)).sum())
    n = a_only + b_only
    k = min(a_only, b_only)
    p_exact = min(1.0, sum(math.comb(n, i) for i in range(k + 1)) * (0.5 ** n) * 2) if n > 0 else 1.0
    return both_ok, a_only, b_only, both_err, p_exact


def best_f1_sweep(y_true, scores):
    best = {"f1": 0.0, "thr": 0.0, "prec": 0.0, "rec": 0.0, "acc": 0.0}
    for thr in np.unique(scores):
        pred = (scores >= thr).astype(int)
        f = float(f1_score(y_true, pred, zero_division=0))
        if f > best["f1"]:
            best = {
                "f1": f,
                "thr": float(thr),
                "prec": float(precision_score(y_true, pred, zero_division=0)),
                "rec": float(recall_score(y_true, pred, zero_division=0)),
                "acc": float(accuracy_score(y_true, pred)),
            }
    return best


def make_models():
    return [
        ("TF-IDF + Logistic Regression", lambda: LogisticRegression(max_iter=1000, random_state=42)),
        ("TF-IDF + LinearSVC", lambda: LinearSVC(random_state=42)),
        ("TF-IDF + Multinomial Naive Bayes", lambda: MultinomialNB()),
    ]


def main():
    model_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    train_csv = os.path.join(model_dir, "data", "requirement_classification", "train.csv")
    test_csv = os.path.join(model_dir, "data", "requirement_classification", "test.csv")
    preds_csv = os.path.join(model_dir, "output", "classifier_predictions.csv")
    out_matched_csv = os.path.join(model_dir, "output", "classical_baselines_matched_predictions.csv")
    out_summary_json = os.path.join(model_dir, "output", "classifier_baselines_summary.json")

    train_df = pd.read_csv(train_csv)
    test_df = pd.read_csv(test_csv)
    preds_df = pd.read_csv(preds_csv)

    if not ((test_df["sentence"] == preds_df["sentence"]).all() and (test_df["label"] == preds_df["true_label"]).all()):
        raise RuntimeError("test.csv and classifier_predictions.csv do not match.")

    X_train_full = train_df["sentence"].values
    y_train_full = train_df["label"].values.astype(int)
    X_train_48, _, y_tr48, _ = train_test_split(
        X_train_full, y_train_full, test_size=0.2, stratify=y_train_full, random_state=42
    )
    X_test = test_df["sentence"].values
    y_test = test_df["label"].values.astype(int)
    db_pred = preds_df["pred_label"].values.astype(int)
    db_prob = preds_df["prob_requirement"].values.astype(float)

    db_auc = float(roc_auc_score(y_test, db_prob))
    db_sweep = best_f1_sweep(y_test, db_prob)
    print(f"=== DISTILBERT (48/12 split -> test.csv) ===")
    print(
        f"  Acc={accuracy_score(y_test, db_pred):.4f} | Prec={precision_score(y_test, db_pred):.4f} | "
        f"Rec={recall_score(y_test, db_pred):.4f} | F1={f1_score(y_test, db_pred):.4f} | "
        f"AUC={db_auc:.4f} | BestF1={db_sweep['f1']:.4f} @ thr={db_sweep['thr']:.5f}\n"
    )

    vec_check = TfidfVectorizer(ngram_range=(1, 2), stop_words="english").fit(X_train_full)
    train_vocab = set(vec_check.vocabulary_.keys())
    analyzer = vec_check.build_analyzer()
    zero_ov = sum(1 for s, lbl in zip(X_test, y_test) if lbl == 1 and not (set(analyzer(s)) & train_vocab))
    print(f"Test positives with ZERO TF-IDF vocab overlap with train.csv: {zero_ov}/{int((y_test == 1).sum())}\n")

    matched_df = pd.DataFrame({
        "sentence": X_test,
        "true_label": y_test,
        "distilbert_pred": db_pred,
    })
    summary = {
        "distilbert": {
            "f1_default": float(f1_score(y_test, db_pred)),
            "auc": db_auc,
            "oracle_best": db_sweep,
        },
        "tfidf_matched": {},
        "sbert_lr_matched": {},
        "tfidf_intest_cv": {},
        "zero_overlap_positives": zero_ov,
    }

    for split_label, slug, X_fit, y_fit in [
        ("MATCHED PROTOCOL: train.csv (60) -> test.csv (100)", "train60", X_train_full, y_train_full),
        ("MATCHED PROTOCOL: 48-row internal split -> test.csv (100)", "train48", X_train_48, y_tr48),
    ]:
        print(f"=== {split_label} ===")
        vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        Xf = vec.fit_transform(X_fit)
        Xt = vec.transform(X_test)
        preds_split = {}
        summary["tfidf_matched"][slug] = {}
        for name, clf_fn in make_models():
            clf = clf_fn()
            clf.fit(Xf, y_fit)
            p = clf.predict(Xt)
            scores = clf.decision_function(Xt) if hasattr(clf, "decision_function") else clf.predict_proba(Xt)[:, 1]
            auc = float(roc_auc_score(y_test, scores))
            sw = best_f1_sweep(y_test, scores)
            preds_split[name] = p
            col = f"{slug}_{name.split('+ ')[1].lower().replace(' ', '_')}"
            matched_df[col] = p
            matched_df[f"{col}_score"] = scores
            bo, ao, cl_o, be, p_exact = mcnemar_exact(y_test, db_pred, p)
            summary["tfidf_matched"][slug][name] = {
                "acc": float(accuracy_score(y_test, p)),
                "prec": float(precision_score(y_test, p, zero_division=0)),
                "rec": float(recall_score(y_test, p, zero_division=0)),
                "f1": float(f1_score(y_test, p, zero_division=0)),
                "auc": auc,
                "oracle_best": sw,
                "mcnemar": [bo, ao, cl_o, be],
                "p_exact": p_exact,
            }
            print(
                f"  {name:34s} | F1={f1_score(y_test, p):.4f} | AUC={auc:.4f} | "
                f"BestF1={sw['f1']:.4f} @ thr={sw['thr']:.4f} | "
                f"McNemar=({bo},{ao},{cl_o},{be}) p={p_exact:.4e}"
            )
        all_same = (
            np.array_equal(preds_split["TF-IDF + Logistic Regression"], preds_split["TF-IDF + LinearSVC"])
            and np.array_equal(preds_split["TF-IDF + Logistic Regression"], preds_split["TF-IDF + Multinomial Naive Bayes"])
        )
        print(f"  All 3 TF-IDF models identical predictions: {all_same}\n")

    matched_df.to_csv(out_matched_csv, index=False)
    print(f"Saved matched predictions to {out_matched_csv}\n")

    # Frozen SBERT (all-MiniLM-L6-v2) + Logistic Regression matched baseline
    try:
        from sentence_transformers import SentenceTransformer
        out_sbert_csv = os.path.join(model_dir, "output", "sbert_lr_matched_predictions.csv")
        emb = SentenceTransformer("all-MiniLM-L6-v2", local_files_only=True)
        X_tr_emb = emb.encode(X_train_full.tolist(), show_progress_bar=False, normalize_embeddings=True)
        X_te_emb = emb.encode(X_test.tolist(), show_progress_bar=False, normalize_embeddings=True)
        X_tr48_emb, _, y_tr48_emb, _ = train_test_split(
            X_tr_emb, y_train_full, test_size=0.2, stratify=y_train_full, random_state=42
        )
        sbert_df = pd.DataFrame({
            "sentence": X_test,
            "true_label": y_test,
            "distilbert_pred": db_pred,
        })
        print("=== MATCHED FROZEN SBERT (all-MiniLM-L6-v2) + Logistic Regression ===")
        for slug, Xf, yf in [("train60", X_tr_emb, y_train_full), ("train48", X_tr48_emb, y_tr48_emb)]:
            clf = LogisticRegression(C=1.0, max_iter=1000, random_state=42)
            clf.fit(Xf, yf)
            p = clf.predict(X_te_emb)
            prob = clf.predict_proba(X_te_emb)[:, 1]
            auc = float(roc_auc_score(y_test, prob))
            sw = best_f1_sweep(y_test, prob)
            sbert_df[f"{slug}_sbert_lr_pred"] = p
            sbert_df[f"{slug}_sbert_lr_prob"] = prob
            bo, ao, cl_o, be, pex = mcnemar_exact(y_test, db_pred, p)
            summary["sbert_lr_matched"][slug] = {
                "acc": float(accuracy_score(y_test, p)),
                "prec": float(precision_score(y_test, p)),
                "rec": float(recall_score(y_test, p)),
                "f1": float(f1_score(y_test, p)),
                "auc": auc,
                "oracle_best": sw,
                "mcnemar": [bo, ao, cl_o, be],
                "p_exact": pex,
            }
            print(
                f"  SBERT+LR ({slug}) | Acc={accuracy_score(y_test, p):.4f} | "
                f"F1={f1_score(y_test, p):.4f} | AUC={auc:.4f} | "
                f"BestF1={sw['f1']:.4f} @ thr={sw['thr']:.4f} (P={sw['prec']:.4f}, R={sw['rec']:.4f}) | "
                f"McNemar=({bo},{ao},{cl_o},{be}) p={pex:.4e}"
            )
        sbert_df.to_csv(out_sbert_csv, index=False)
        print(f"Saved SBERT+LR matched predictions to {out_sbert_csv}\n")
    except Exception as exc:
        print(f"[Note] Skipped SBERT+LR baseline ({exc})\n")

    print("=== SECONDARY REFERENCE: In-test 5-fold CV (test.csv, seed 42) ===")
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    oof_by_model = {}
    for name, clf_fn in make_models():
        accs, precs, recs, f1s = [], [], [], []
        oof = np.zeros_like(y_test)
        oof_scores = np.zeros_like(y_test, dtype=float)
        for train_idx, test_idx in skf.split(X_test, y_test):
            vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
            X_tr = vec.fit_transform(X_test[train_idx])
            X_te = vec.transform(X_test[test_idx])
            clf = clf_fn()
            clf.fit(X_tr, y_test[train_idx])
            fold_pred = clf.predict(X_te)
            fold_sc = clf.decision_function(X_te) if hasattr(clf, "decision_function") else clf.predict_proba(X_te)[:, 1]
            oof[test_idx] = fold_pred
            oof_scores[test_idx] = fold_sc
            accs.append(accuracy_score(y_test[test_idx], fold_pred))
            precs.append(precision_score(y_test[test_idx], fold_pred, zero_division=0))
            recs.append(recall_score(y_test[test_idx], fold_pred, zero_division=0))
            f1s.append(f1_score(y_test[test_idx], fold_pred, zero_division=0))
        oof_auc = float(roc_auc_score(y_test, oof_scores))
        oof_by_model[name] = oof
        summary["tfidf_intest_cv"][name] = {
            "acc_mean": float(np.mean(accs)), "acc_sd": float(np.std(accs, ddof=1)),
            "prec_mean": float(np.mean(precs)), "prec_sd": float(np.std(precs, ddof=1)),
            "rec_mean": float(np.mean(recs)), "rec_sd": float(np.std(recs, ddof=1)),
            "f1_mean": float(np.mean(f1s)), "f1_sd": float(np.std(f1s, ddof=1)),
            "oof_auc": oof_auc,
        }
        print(
            f"  {name:34s} | F1={np.mean(f1s):.4f}±{np.std(f1s, ddof=1):.4f} | OOF AUC={oof_auc:.4f}"
        )

    bo, ao, cl_o, be, p_exact = mcnemar_exact(y_test, db_pred, oof_by_model["TF-IDF + Multinomial Naive Bayes"])
    print(f"  McNemar (DistilBERT vs in-test CV MNB): ({bo},{ao},{cl_o},{be}) p={p_exact:.4f}")
    with open(out_summary_json, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"Saved summary JSON to {out_summary_json}")


if __name__ == "__main__":
    main()
