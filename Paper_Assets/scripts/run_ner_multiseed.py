"""
run_ner_multiseed.py
====================
Evaluates spaCy BERT NER reproducibility across three seeds (42, 123, 7)
under the 7,500-step schedule (ner_model/config.cfg) on:
  1. Clean 4,722-sentence split (requirements_ner_train.json)
  2. Repaired Merged 5,472-sentence split (train.spacy = 4,722 + 250 noisy + 500 repaired boundary)

Evaluates each trained checkpoint in-process on:
  - dev.spacy (n=591)
  - test.spacy (n=592: 500 synthetic + 92 real/formal)
  - real_formal_test_92.spacy (n=92 non-synthetic subset of test.spacy)
  - karaf_ood_test_120.spacy (n=120 author-annotated Apache Karaf OOD test set)

Exports token-level confusion matrix of the converged seed=42 merged model
to model/output/confusion_matrix_ner_token.csv and full n=3 summaries to
model/output/ner_multiseed_metrics.json.
"""

import json
import os
import shutil
import subprocess
import sys
import numpy as np
import pandas as pd
import spacy
from spacy.scorer import Scorer
from spacy.tokens import DocBin
from spacy.training import Example, offsets_to_biluo_tags
from spacy.util import filter_spans


def build_clean_4722_spacy(train_json_path: str, out_spacy_path: str) -> None:
    nlp = spacy.blank("en")
    with open(train_json_path, encoding="utf-8") as f:
        raw = json.load(f)
    db = DocBin()
    for text, ann in raw:
        doc = nlp.make_doc(text)
        spans = []
        for s, e, l in ann.get("entities", []):
            sp = doc.char_span(s, e, label=l, alignment_mode="contract")
            if sp is None:
                sp = doc.char_span(s, e, label=l, alignment_mode="expand")
            if sp is not None:
                spans.append(sp)
        doc.ents = filter_spans(spans)
        db.add(doc)
    db.to_disk(out_spacy_path)


def summarize_eval_block(runs: list[dict], split_key: str) -> dict:
    ps = [r[split_key]["ents_p"] for r in runs]
    rs = [r[split_key]["ents_r"] for r in runs]
    fs = [r[split_key]["ents_f"] for r in runs]

    all_types = ["ACTION", "ACTOR", "CONSTRAINT", "FEATURE", "PRIORITY", "QUALITY"]
    per_type_summary = {}
    for et in all_types:
        vals = [r[split_key]["ents_per_type"].get(et, {}).get("f", 0.0) for r in runs]
        per_type_summary[et] = {
            "mean_f": float(np.mean(vals)),
            "sd_f": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0,
        }
    macro_means = [v["mean_f"] for v in per_type_summary.values()] if per_type_summary else [0.0]

    return {
        "ents_p_mean": float(np.mean(ps)),
        "ents_p_sd": float(np.std(ps, ddof=1)) if len(ps) > 1 else 0.0,
        "ents_r_mean": float(np.mean(rs)),
        "ents_r_sd": float(np.std(rs, ddof=1)) if len(rs) > 1 else 0.0,
        "ents_f_mean": float(np.mean(fs)),
        "ents_f_sd": float(np.std(fs, ddof=1)) if len(fs) > 1 else 0.0,
        "macro_class_f_mean": float(np.mean(macro_means)),
        "per_type_f_mean_sd": per_type_summary,
    }


def summarize_runs(runs: list[dict]) -> dict:
    return {
        "seeds": [r["seed"] for r in runs],
        "n_seeds": len(runs),
        "per_seed": runs,
        "dev_summary": summarize_eval_block(runs, "dev"),
        "test_summary": summarize_eval_block(runs, "test"),
        "real_formal_92_summary": summarize_eval_block(runs, "real_formal_92"),
        "karaf_ood_120_summary": summarize_eval_block(runs, "karaf_ood_120"),
    }


def score_split_inprocess(nlp, split_path: str) -> dict:
    db = DocBin().from_disk(split_path)
    examples = [Example(nlp(g.text), g) for g in db.get_docs(nlp.vocab)]
    m = Scorer().score(examples)
    return {
        "ents_p": float(m["ents_p"]),
        "ents_r": float(m["ents_r"]),
        "ents_f": float(m["ents_f"]),
        "ents_per_type": m.get("ents_per_type", {}),
    }


def export_token_cm(nlp, test_spacy: str, out_csv: str) -> None:
    db = DocBin().from_disk(test_spacy)
    gold_docs = list(db.get_docs(nlp.vocab))
    labels = ["ACTION", "ACTOR", "CONSTRAINT", "FEATURE", "O", "PRIORITY", "QUALITY"]
    cm = {g: {p: 0 for p in labels} for g in labels}

    def base_tag(biluo: str) -> str:
        if biluo in ("O", "-"):
            return "O"
        return biluo.split("-", 1)[1] if "-" in biluo else biluo

    for gdoc in gold_docs:
        pdoc = nlp(gdoc.text)
        g_tags = [base_tag(t) for t in offsets_to_biluo_tags(gdoc, [(e.start_char, e.end_char, e.label_) for e in gdoc.ents])]
        p_tags = [base_tag(t) for t in offsets_to_biluo_tags(pdoc, [(e.start_char, e.end_char, e.label_) for e in pdoc.ents])]
        for gt, pt in zip(g_tags, p_tags):
            if gt in cm and pt in cm[gt]:
                cm[gt][pt] += 1
    df_cm = pd.DataFrame([[cm[g][p] for p in labels] for g in labels], index=labels, columns=labels)
    df_cm.to_csv(out_csv)


def train_and_eval_seed(
    seed: int,
    cfg: str,
    tr_path: str,
    dev_spacy: str,
    test_spacy: str,
    real92_spacy: str,
    karaf120_spacy: str,
    seed_dir: str,
    cache_json_path: str,
    model_dir: str,
    env: dict,
    export_cm_path: str | None = None,
) -> dict:
    best_model = os.path.join(seed_dir, "model-best")
    if os.path.exists(cache_json_path):
        with open(cache_json_path, encoding="utf-8") as cf:
            return json.load(cf)

    if not os.path.isdir(best_model):
        print(f"\n=== Training NER seed={seed} on {os.path.basename(tr_path)} (max_steps=7500) ===")
        cmd_train = [
            sys.executable, "-m", "spacy", "train", cfg,
            "--output", seed_dir,
            "--paths.train", tr_path,
            "--paths.dev", dev_spacy,
            "--system.seed", str(seed),
            "--gpu-id", "0",
        ]
        res_tr = subprocess.run(cmd_train, cwd=model_dir, env=env)
        if res_tr.returncode != 0:
            raise RuntimeError(f"spacy train failed for seed={seed}")
    else:
        print(f"\n=== Reusing completed 7,500-step checkpoint at {seed_dir} ===")

    best_meta_path = os.path.join(best_model, "meta.json")
    best_step = None
    if os.path.exists(best_meta_path):
        with open(best_meta_path, encoding="utf-8") as mf:
            best_step = json.load(mf).get("performance", {}).get("step")

    nlp = spacy.load(best_model)
    res_obj = {
        "seed": seed,
        "best_step": best_step,
        "dev": score_split_inprocess(nlp, dev_spacy),
        "test": score_split_inprocess(nlp, test_spacy),
        "real_formal_92": score_split_inprocess(nlp, real92_spacy),
        "karaf_ood_120": score_split_inprocess(nlp, karaf120_spacy),
    }
    if export_cm_path:
        export_token_cm(nlp, test_spacy, export_cm_path)
        print(f"Exported converged token confusion matrix -> {export_cm_path}")

    with open(cache_json_path, "w", encoding="utf-8") as cf:
        json.dump(res_obj, cf, indent=2)
    return res_obj


def main():
    model_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cfg = os.path.join(model_dir, "ner_model", "config.cfg")
    train_5472_spacy = os.path.join(model_dir, "data", "ner", "train.spacy")
    train_4722_json = os.path.join(model_dir, "data", "ner", "requirements_ner_train.json")
    dev_spacy = os.path.join(model_dir, "data", "ner", "dev.spacy")
    test_spacy = os.path.join(model_dir, "data", "ner", "test.spacy")
    real92_spacy = os.path.join(model_dir, "data", "ner", "real_formal_test_92.spacy")
    karaf120_spacy = os.path.join(model_dir, "data", "ner", "karaf_ood_test_120.spacy")
    out_dir = os.path.join(model_dir, "output")
    tmp_root = os.path.join(model_dir, "output", "_ner_seeds_tmp_7500")
    cupy_cache = os.path.join(tmp_root, "_cupy_cache")
    os.makedirs(cupy_cache, exist_ok=True)
    user_cupy = os.path.expanduser("~/.cupy/kernel_cache")
    if os.path.isdir(user_cupy):
        for fn in os.listdir(user_cupy):
            src_f = os.path.join(user_cupy, fn)
            dst_f = os.path.join(cupy_cache, fn)
            if os.path.isfile(src_f) and not os.path.exists(dst_f):
                try:
                    shutil.copy2(src_f, dst_f)
                except OSError:
                    pass

    train_4722_spacy = os.path.join(tmp_root, "train_4722.spacy")
    if not os.path.exists(train_4722_spacy):
        build_clean_4722_spacy(train_4722_json, train_4722_spacy)

    env = os.environ.copy()
    env["HF_HUB_OFFLINE"] = "1"
    env["CUPY_CACHE_DIR"] = cupy_cache
    msvc_bin = r"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64"
    if os.path.isdir(msvc_bin):
        env["PATH"] = msvc_bin + os.pathsep + env.get("PATH", "")

    seeds = [42, 123, 7]

    clean_runs = []
    for s in seeds:
        clean_runs.append(train_and_eval_seed(
            s, cfg, train_4722_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
            os.path.join(tmp_root, f"clean4722_{s}"),
            os.path.join(tmp_root, f"clean4722_eval_{s}.json"),
            model_dir, env,
        ))

    aug_runs = []
    for s in seeds:
        cm_out = os.path.join(out_dir, "confusion_matrix_ner_token.csv") if s == 42 else None
        aug_runs.append(train_and_eval_seed(
            s, cfg, train_5472_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
            os.path.join(tmp_root, f"aug5472_{s}"),
            os.path.join(tmp_root, f"aug5472_eval_{s}.json"),
            model_dir, env,
            export_cm_path=cm_out,
        ))

    summary_clean = summarize_runs(clean_runs)
    summary_aug = summarize_runs(aug_runs)

    out_obj = {
        "max_steps": 7500,
        "n_seeds": len(seeds),
        "seeds": seeds,
        "clean_4722": summary_clean,
        "augmented_5472_repaired": summary_aug,
        "test_summary": summary_clean["test_summary"],
        "dev_summary": summary_clean["dev_summary"],
    }

    out_path = os.path.join(out_dir, "ner_multiseed_metrics.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out_obj, f, indent=2)
    print("\nSaved 7,500-step 3-seed NER replication summary to:", out_path)
    print(f"Clean 4,722 | Test592 F1={summary_clean['test_summary']['ents_f_mean']:.4f}±{summary_clean['test_summary']['ents_f_sd']:.4f} | Real92 F1={summary_clean['real_formal_92_summary']['ents_f_mean']:.4f}±{summary_clean['real_formal_92_summary']['ents_f_sd']:.4f} | Karaf120 F1={summary_clean['karaf_ood_120_summary']['ents_f_mean']:.4f}±{summary_clean['karaf_ood_120_summary']['ents_f_sd']:.4f}")
    print(f"Merged 5,472| Test592 F1={summary_aug['test_summary']['ents_f_mean']:.4f}±{summary_aug['test_summary']['ents_f_sd']:.4f} | Real92 F1={summary_aug['real_formal_92_summary']['ents_f_mean']:.4f}±{summary_aug['real_formal_92_summary']['ents_f_sd']:.4f} | Karaf120 F1={summary_aug['karaf_ood_120_summary']['ents_f_mean']:.4f}±{summary_aug['karaf_ood_120_summary']['ents_f_sd']:.4f}")

    shutil.rmtree(tmp_root, ignore_errors=True)


if __name__ == "__main__":
    main()
