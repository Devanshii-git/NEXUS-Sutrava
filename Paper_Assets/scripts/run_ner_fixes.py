"""
run_ner_fixes.py
================
Targeted GPU NER fixes under ner_model/config.cfg (max_steps = 7,500, patience = 0):
  1. Re-trains Repaired Merged 5,472 seed=2024 with patience=0 to verify full 7,500-step
     convergence while preserving the earlier patience=1,200 early-stop record (0.6294)
     as a diagnostic artifact.
  2. Trains Unrepaired Merged 5,472 seed=42 (patience=0), exports its model-best to
     model/ner_model/output/model-best (aligning the pipeline with the ablation-favoured
     Unrepaired Merged configuration), and exports confusion_matrix_ner_token.csv.
  3. Computes exact two-sided Welch's t-tests across all 5 seeds on Test592, Real92,
     and Karaf120, saves model/output/model_manifest.json (SHA-256 + sizes for both
     exported NER and DistilBERT checkpoints), and updates ner_multiseed_metrics.json.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

from scipy import stats
import spacy
from spacy.tokens import DocBin
from spacy.util import filter_spans

MODEL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, MODEL_DIR)

from evaluation.run_ner_multiseed import summarize_runs, train_and_eval_seed


def build_unrepaired_5472(out_spacy: str) -> None:
    ner_data_dir = os.path.join(MODEL_DIR, "data", "ner")
    with open(os.path.join(ner_data_dir, "requirements_ner_train.json"), encoding="utf-8") as f:
        tr = json.load(f)
    with open(os.path.join(ner_data_dir, "noisy_samples.json"), encoding="utf-8") as f:
        ns = json.load(f)
    raw_b = subprocess.check_output(["git", "show", "fecdf70:model/data/ner/boundary_samples.json"])
    ub = json.loads(raw_b)
    merged = tr + ns + ub
    nlp = spacy.blank("en")
    db = DocBin()
    for text, ann in merged:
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
    db.to_disk(out_spacy)


def compute_welch(blk_a: dict, blk_b: dict, split_key: str) -> dict:
    a = [r[split_key]["ents_f"] for r in blk_a["per_seed"]]
    b = [r[split_key]["ents_f"] for r in blk_b["per_seed"]]
    t_val, p_val = stats.ttest_ind(a, b, equal_var=False)
    return {
        "n_a": len(a),
        "n_b": len(b),
        "mean_a": float(sum(a) / len(a)),
        "mean_b": float(sum(b) / len(b)),
        "t_stat": float(t_val),
        "p_value_two_sided": float(p_val),
    }


def build_dir_manifest(directory: str) -> list[dict]:
    entries = []
    for dp, _, fns in sorted(os.walk(directory)):
        for fn in sorted(fns):
            full = os.path.join(dp, fn)
            rel = os.path.relpath(full, MODEL_DIR).replace("\\", "/")
            h = hashlib.sha256()
            with open(full, "rb") as f:
                for chunk in iter(lambda: f.read(65536), b""):
                    h.update(chunk)
            entries.append({"path": rel, "bytes": os.path.getsize(full), "sha256": h.hexdigest()})
    return entries


def main():
    out_dir = os.path.join(MODEL_DIR, "output")
    tmp_root = os.path.join(out_dir, "_ner_fixes_tmp")
    os.makedirs(tmp_root, exist_ok=True)

    cfg = os.path.join(MODEL_DIR, "ner_model", "config.cfg")
    train_5472_spacy = os.path.join(MODEL_DIR, "data", "ner", "train.spacy")
    dev_spacy = os.path.join(MODEL_DIR, "data", "ner", "dev.spacy")
    test_spacy = os.path.join(MODEL_DIR, "data", "ner", "test.spacy")
    real92_spacy = os.path.join(MODEL_DIR, "data", "ner", "real_formal_test_92.spacy")
    karaf120_spacy = os.path.join(MODEL_DIR, "data", "ner", "karaf_ood_test_120.spacy")

    unrep_spacy = os.path.join(tmp_root, "train_unrepaired_5472.spacy")
    if not os.path.exists(unrep_spacy):
        build_unrepaired_5472(unrep_spacy)

    cupy_cache = os.path.join(tmp_root, "_cupy_cache")
    os.makedirs(cupy_cache, exist_ok=True)
    user_cupy = os.path.expanduser("~/.cupy/kernel_cache")
    if os.path.isdir(user_cupy):
        for fn in os.listdir(user_cupy):
            src_f, dst_f = os.path.join(user_cupy, fn), os.path.join(cupy_cache, fn)
            if os.path.isfile(src_f) and not os.path.exists(dst_f):
                try:
                    shutil.copy2(src_f, dst_f)
                except OSError:
                    pass

    env = os.environ.copy()
    env["HF_HUB_OFFLINE"] = "1"
    env["CUPY_CACHE_DIR"] = cupy_cache
    msvc_bin = r"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Tools\MSVC\14.44.35207\bin\Hostx64\x64"
    if os.path.isdir(msvc_bin):
        env["PATH"] = msvc_bin + os.pathsep + env.get("PATH", "")

    metrics_path = os.path.join(out_dir, "ner_multiseed_metrics.json")
    with open(metrics_path, encoding="utf-8") as f:
        existing = json.load(f)

    # Preserve historical patience=1200 seed=2024 diagnostic record
    archived_2024 = next(
        (r for r in existing["augmented_5472_repaired"]["per_seed"] if r["seed"] == 2024),
        None,
    )

    t0 = time.time()

    # Run 1: Repaired Merged 5,472 seed=2024 with patience=0
    rep_2024_dir = os.path.join(tmp_root, "rep5472_2024_p0")
    rep_2024_rec = train_and_eval_seed(
        2024, cfg, train_5472_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
        rep_2024_dir, os.path.join(tmp_root, "rep5472_2024_p0_eval.json"),
        MODEL_DIR, env,
    )
    print(f"\n[Repaired seed=2024 patience=0] Test592={rep_2024_rec['test']['ents_f']:.4f} Real92={rep_2024_rec['real_formal_92']['ents_f']:.4f} Karaf120={rep_2024_rec['karaf_ood_120']['ents_f']:.4f}", flush=True)

    # Run 2: Unrepaired Merged 5,472 seed=42 (patience=0) -> export as model/ner_model/output/model-best + token CM
    unrep_42_dir = os.path.join(tmp_root, "unrep5472_42_p0")
    cm_out = os.path.join(out_dir, "confusion_matrix_ner_token.csv")
    unrep_42_rec = train_and_eval_seed(
        42, cfg, unrep_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
        unrep_42_dir, os.path.join(tmp_root, "unrep5472_42_p0_eval.json"),
        MODEL_DIR, env, export_cm_path=cm_out,
    )
    print(f"[Unrepaired seed=42 patience=0] Test592={unrep_42_rec['test']['ents_f']:.4f} Real92={unrep_42_rec['real_formal_92']['ents_f']:.4f} Karaf120={unrep_42_rec['karaf_ood_120']['ents_f']:.4f}", flush=True)

    target_best = os.path.join(MODEL_DIR, "ner_model", "output", "model-best")
    src_best = os.path.join(unrep_42_dir, "model-best")
    shutil.rmtree(target_best, ignore_errors=True)
    shutil.copytree(src_best, target_best)
    print(f"Exported ablation-favoured Unrepaired Merged seed=42 checkpoint -> {target_best}", flush=True)

    # Rebuild 5-seed summaries cleanly
    clean_blk = summarize_runs(existing["clean_4722"]["per_seed"])

    unrep_per_seed = [unrep_42_rec if r["seed"] == 42 else r for r in existing["unrepaired_merged_5472"]["per_seed"]]
    unrep_blk = summarize_runs(unrep_per_seed)

    rep_per_seed = [rep_2024_rec if r["seed"] == 2024 else r for r in existing["augmented_5472_repaired"]["per_seed"]]
    rep_blk = summarize_runs(rep_per_seed)

    welch_tests = {
        "unrepaired_vs_clean": {
            sp: compute_welch(unrep_blk, clean_blk, sp)
            for sp in ("test", "real_formal_92", "karaf_ood_120")
        },
        "unrepaired_vs_repaired": {
            sp: compute_welch(unrep_blk, rep_blk, sp)
            for sp in ("test", "real_formal_92", "karaf_ood_120")
        },
        "repaired_vs_clean": {
            sp: compute_welch(rep_blk, clean_blk, sp)
            for sp in ("test", "real_formal_92", "karaf_ood_120")
        },
    }

    out_obj = {
        "max_steps": 7500,
        "patience": 0,
        "n_seeds": 5,
        "seeds": [42, 123, 7, 100, 2024],
        "pipeline_exported_model": "unrepaired_merged_5472_seed42",
        "clean_4722": clean_blk,
        "unrepaired_merged_5472": unrep_blk,
        "augmented_5472_repaired": rep_blk,
        "repaired_seed2024_patience1200_archived": archived_2024,
        "welch_tests": welch_tests,
        "test_summary": clean_blk["test_summary"],
        "dev_summary": clean_blk["dev_summary"],
    }

    for fname in ("ner_multiseed_metrics.json", "ner_multiseed_results.json"):
        with open(os.path.join(out_dir, fname), "w", encoding="utf-8") as f:
            json.dump(out_obj, f, indent=2)

    manifest = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "note": "Exact SHA-256 weight manifest for exported DistilBERT classifier and Unrepaired Merged 5,472 seed=42 NER checkpoint (recommended for exact reproduction alongside Zenodo/HF binary archival due to CUDA non-determinism across retrains).",
        "classifier_saved_model": build_dir_manifest(os.path.join(MODEL_DIR, "requirement_classifier", "saved_model")),
        "ner_model_best": build_dir_manifest(target_best),
    }
    with open(os.path.join(out_dir, "model_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    shutil.rmtree(tmp_root, ignore_errors=True)
    print(f"\nCOMPLETED ALL GPU FIXES in {(time.time() - t0)/60.0:.1f} min!", flush=True)
    print("Welch Unrepaired vs Clean Karaf120:", welch_tests["unrepaired_vs_clean"]["karaf_ood_120"])
    print("Welch Unrepaired vs Repaired Karaf120:", welch_tests["unrepaired_vs_repaired"]["karaf_ood_120"])


if __name__ == "__main__":
    main()
