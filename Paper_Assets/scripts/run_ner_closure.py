"""
run_ner_closure.py
==================
Full experimental closure for SUTRAVA NER under ner_model/config.cfg (max_steps = 7,500):
  1. Unrepaired Merged 5,472 ablation (Clean 4,722 + 250 noisy + 500 unrepaired boundary)
  2. Reproducible Seed-42 Repaired Merged 5,472 checkpoint export -> model/ner_model/output/model-best
  3. 5-seed expansion {42, 123, 7, 100, 2024} across Clean 4,722, Unrepaired Merged 5,472,
     and Repaired Merged 5,472, reusing verified {42, 123, 7} Clean & {123, 7} Repaired records
     from seed3_backup.json.

All splits are scored in-process on:
  - dev.spacy (n=591)
  - test.spacy (n=592; 84.5% synthetic)
  - real_formal_test_92.spacy (n=92; 0% synthetic formal/PURE subset)
  - karaf_ood_test_120.spacy (n=120; Apache Karaf Jira OOD benchmark)
"""

import json
import os
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.run_ner_multiseed import (
    build_clean_4722_spacy,
    summarize_runs,
    train_and_eval_seed,
)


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
    tmp_root = os.path.join(out_dir, "_ner_ablation_tmp")
    os.makedirs(tmp_root, exist_ok=True)

    train_4722_spacy = os.path.join(tmp_root, "train_4722.spacy")
    if not os.path.exists(train_4722_spacy):
        build_clean_4722_spacy(train_4722_json, train_4722_spacy)

    train_unrep_5472_spacy = os.path.join(tmp_root, "train_unrepaired_5472.spacy")
    if not os.path.exists(train_unrep_5472_spacy):
        raise FileNotFoundError(f"Missing {train_unrep_5472_spacy}")

    # Pre-populate verified {42, 123, 7} Clean and {123, 7} Repaired eval caches from seed3_backup.json
    backup_path = os.path.join(tmp_root, "seed3_backup.json")
    if os.path.exists(backup_path):
        with open(backup_path, encoding="utf-8") as bf:
            bdata = json.load(bf)
        for rec in bdata.get("clean_4722", {}).get("per_seed", []):
            s = rec["seed"]
            cpath = os.path.join(tmp_root, f"clean4722_eval_{s}.json")
            if not os.path.exists(cpath):
                with open(cpath, "w", encoding="utf-8") as cf:
                    json.dump(rec, cf, indent=2)
        for rec in bdata.get("augmented_5472_repaired", {}).get("per_seed", []):
            s = rec["seed"]
            if s in (123, 7):
                cpath = os.path.join(tmp_root, f"aug5472_eval_{s}.json")
                if not os.path.exists(cpath):
                    with open(cpath, "w", encoding="utf-8") as cf:
                        json.dump(rec, cf, indent=2)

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

    seeds_3 = [42, 123, 7]
    seeds_5 = [42, 123, 7, 100, 2024]

    t_start = time.time()

    # Phase 1A: 3-seed Unrepaired Merged 5,472 ablation
    unrep_runs = {}
    for s in seeds_3:
        rec = train_and_eval_seed(
            s, cfg, train_unrep_5472_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
            os.path.join(tmp_root, f"unrep5472_{s}"),
            os.path.join(tmp_root, f"unrep5472_eval_{s}.json"),
            model_dir, env,
        )
        unrep_runs[s] = rec
        print(f"[Unrepaired 5472 seed={s}] Test592={rec['test']['ents_f']:.4f} Real92={rec['real_formal_92']['ents_f']:.4f} Karaf120={rec['karaf_ood_120']['ents_f']:.4f}", flush=True)

    # Phase 1B: Re-run Repaired Merged 5,472 seed=42 and persist checkpoint -> model/ner_model/output/model-best
    aug_runs = {}
    for s in [123, 7]:
        with open(os.path.join(tmp_root, f"aug5472_eval_{s}.json"), encoding="utf-8") as cf:
            aug_runs[s] = json.load(cf)

    cm_out = os.path.join(out_dir, "confusion_matrix_ner_token.csv")
    aug_42_dir = os.path.join(tmp_root, "aug5472_42")
    aug_runs[42] = train_and_eval_seed(
        42, cfg, train_5472_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
        aug_42_dir,
        os.path.join(tmp_root, "aug5472_eval_42.json"),
        model_dir, env,
        export_cm_path=cm_out,
    )
    print(f"[Repaired 5472 seed=42] Test592={aug_runs[42]['test']['ents_f']:.4f} Real92={aug_runs[42]['real_formal_92']['ents_f']:.4f} Karaf120={aug_runs[42]['karaf_ood_120']['ents_f']:.4f}", flush=True)

    # Save reproducible converged checkpoint to model/ner_model/output/model-best
    target_best = os.path.join(model_dir, "ner_model", "output", "model-best")
    src_best = os.path.join(aug_42_dir, "model-best")
    if os.path.isdir(src_best):
        os.makedirs(os.path.dirname(target_best), exist_ok=True)
        shutil.rmtree(target_best, ignore_errors=True)
        shutil.copytree(src_best, target_best)
        print(f"Saved reproducible converged checkpoint -> {target_best}", flush=True)

    # Save intermediate 3-seed milestone
    clean_runs = {}
    for s in seeds_3:
        with open(os.path.join(tmp_root, f"clean4722_eval_{s}.json"), encoding="utf-8") as cf:
            clean_runs[s] = json.load(cf)

    milestone3 = {
        "max_steps": 7500,
        "n_seeds": 3,
        "seeds": seeds_3,
        "clean_4722": summarize_runs([clean_runs[s] for s in seeds_3]),
        "unrepaired_merged_5472": summarize_runs([unrep_runs[s] for s in seeds_3]),
        "augmented_5472_repaired": summarize_runs([aug_runs[s] for s in seeds_3]),
    }
    with open(os.path.join(tmp_root, "ner_ablation_3seed.json"), "w", encoding="utf-8") as mf:
        json.dump(milestone3, mf, indent=2)
    print("Saved 3-seed milestone -> ner_ablation_3seed.json", flush=True)

    # Phase 2: Expand all 3 variants to n=5 seeds {42, 123, 7, 100, 2024}
    for s in [100, 2024]:
        unrep_runs[s] = train_and_eval_seed(
            s, cfg, train_unrep_5472_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
            os.path.join(tmp_root, f"unrep5472_{s}"),
            os.path.join(tmp_root, f"unrep5472_eval_{s}.json"),
            model_dir, env,
        )
        print(f"[Unrepaired 5472 seed={s}] Test592={unrep_runs[s]['test']['ents_f']:.4f} Real92={unrep_runs[s]['real_formal_92']['ents_f']:.4f} Karaf120={unrep_runs[s]['karaf_ood_120']['ents_f']:.4f}", flush=True)

        clean_runs[s] = train_and_eval_seed(
            s, cfg, train_4722_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
            os.path.join(tmp_root, f"clean4722_{s}"),
            os.path.join(tmp_root, f"clean4722_eval_{s}.json"),
            model_dir, env,
        )
        print(f"[Clean 4722 seed={s}] Test592={clean_runs[s]['test']['ents_f']:.4f} Real92={clean_runs[s]['real_formal_92']['ents_f']:.4f} Karaf120={clean_runs[s]['karaf_ood_120']['ents_f']:.4f}", flush=True)

        aug_runs[s] = train_and_eval_seed(
            s, cfg, train_5472_spacy, dev_spacy, test_spacy, real92_spacy, karaf120_spacy,
            os.path.join(tmp_root, f"aug5472_{s}"),
            os.path.join(tmp_root, f"aug5472_eval_{s}.json"),
            model_dir, env,
        )
        print(f"[Repaired 5472 seed={s}] Test592={aug_runs[s]['test']['ents_f']:.4f} Real92={aug_runs[s]['real_formal_92']['ents_f']:.4f} Karaf120={aug_runs[s]['karaf_ood_120']['ents_f']:.4f}", flush=True)

    summary_clean = summarize_runs([clean_runs[s] for s in seeds_5])
    summary_unrep = summarize_runs([unrep_runs[s] for s in seeds_5])
    summary_aug = summarize_runs([aug_runs[s] for s in seeds_5])

    out_obj = {
        "max_steps": 7500,
        "n_seeds": len(seeds_5),
        "seeds": seeds_5,
        "clean_4722": summary_clean,
        "unrepaired_merged_5472": summary_unrep,
        "augmented_5472_repaired": summary_aug,
        "test_summary": summary_clean["test_summary"],
        "dev_summary": summary_clean["dev_summary"],
    }

    for fname in ("ner_multiseed_metrics.json", "ner_multiseed_results.json"):
        out_path = os.path.join(out_dir, fname)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(out_obj, f, indent=2)

    elapsed_min = (time.time() - t_start) / 60.0
    print(f"\nALL 5-SEED NER RUNS COMPLETE in {elapsed_min:.1f} min!", flush=True)
    print(f"Clean 4,722    | Test592={summary_clean['test_summary']['ents_f_mean']:.4f}±{summary_clean['test_summary']['ents_f_sd']:.4f} | Real92={summary_clean['real_formal_92_summary']['ents_f_mean']:.4f}±{summary_clean['real_formal_92_summary']['ents_f_sd']:.4f} | Karaf120={summary_clean['karaf_ood_120_summary']['ents_f_mean']:.4f}±{summary_clean['karaf_ood_120_summary']['ents_f_sd']:.4f}", flush=True)
    print(f"Unrepaired 5472| Test592={summary_unrep['test_summary']['ents_f_mean']:.4f}±{summary_unrep['test_summary']['ents_f_sd']:.4f} | Real92={summary_unrep['real_formal_92_summary']['ents_f_mean']:.4f}±{summary_unrep['real_formal_92_summary']['ents_f_sd']:.4f} | Karaf120={summary_unrep['karaf_ood_120_summary']['ents_f_mean']:.4f}±{summary_unrep['karaf_ood_120_summary']['ents_f_sd']:.4f}", flush=True)
    print(f"Repaired 5472  | Test592={summary_aug['test_summary']['ents_f_mean']:.4f}±{summary_aug['test_summary']['ents_f_sd']:.4f} | Real92={summary_aug['real_formal_92_summary']['ents_f_mean']:.4f}±{summary_aug['real_formal_92_summary']['ents_f_sd']:.4f} | Karaf120={summary_aug['karaf_ood_120_summary']['ents_f_mean']:.4f}±{summary_aug['karaf_ood_120_summary']['ents_f_sd']:.4f}", flush=True)


if __name__ == "__main__":
    main()
