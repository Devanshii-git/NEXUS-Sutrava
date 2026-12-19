"""
run_reproducible_karaf_e2e.py
=============================
Executes the fully reproducible patched SUTRAVA pipeline end-to-end using:
  - DistilBERT requirement detector (model/requirement_classifier/saved_model, 48/12 split)
  - Converged 7,500-step NER checkpoint (model/ner_model/output/model-best, Unrepaired Merged 5,472 seed=42)
  - Patched JSONPreprocessor ({code}/{noformat}/h[1-6]./link stripping)
  - Patched RequirementClusterer (UMAP + HDBSCAN + sanitized cluster naming)
  - Fixed 3-layer deterministic prioritization cascade (L1 -> L2 -> L3 batch guard <=30%)
  - T5-small cluster summarization & updated ExplainabilityEngine/OutputGenerator

Outputs:
  - model/output/e2e_reproducible_results.json / .md
  - model/output/karaf_reproducible_results.json / .md
  - model/output/karaf_reproducible_audit_50_sample.csv (50 seeded items with Issue key traceability)
  - model/output/karaf_reproducible_summary.json (exact corpus counts, ablation, markup/cluster checks)
"""

import json
import os
import random
import shutil
import sys
import time

import pandas as pd

MODEL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = os.path.dirname(MODEL_DIR)
sys.path.insert(0, MODEL_DIR)

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(MODEL_DIR, "output", "_numba_cache")
os.makedirs(os.environ["NUMBA_CACHE_DIR"], exist_ok=True)

from evaluation.reproduce_guard_fix import load_as_clusters, run_ablation
from inference_pipeline.pipeline import RequirementsEngineeringPipeline
from prioritization.final_arbiter import FinalPriorityArbiter
from prioritization.prioritizer import RequirementPrioritizer
from run_e2e_validation import PAYLOAD


def extract_issue_payload(row: pd.Series, comment_cols: list[str]) -> tuple[str, dict]:
    comments = []
    for col in comment_cols:
        val = row[col]
        if pd.notna(val) and str(val).strip():
            parts = str(val).split(";", 2)
            c = (parts[2] if len(parts) == 3 else str(val)).rstrip("; \t\r\n")
            if c:
                comments.append(c)
    payload = {
        "summary": "" if pd.isna(row["Summary"]) else str(row["Summary"]),
        "description": "" if pd.isna(row["Description"]) else str(row["Description"]),
    }
    if comments:
        payload["comments"] = comments
    return str(row["Issue key"]), payload


def summarize_output(json_path: str) -> dict:
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)
    groups = data.get("requirement_groups", [])
    reqs = [r for g in groups for r in g.get("requirements", [])]
    multi = [g for g in groups if len(g.get("requirements", [])) >= 4]
    single = [g for g in groups if len(g.get("requirements", [])) == 1]

    pri = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
    no_action = 0
    no_feature = 0
    no_actor = 0
    stub_exact = 0
    ends_shall = 0
    markup_hits = 0
    guard_demotions = 0
    unexplained_high = 0
    overrides = 0
    confs = []

    for r in reqs:
        pri[r.get("priority", "LOW")] += 1
        ents = r.get("entities", {})
        if not ents.get("actions"):
            no_action += 1
        if not ents.get("features"):
            no_feature += 1
        if not ents.get("actors"):
            no_actor += 1
        st = r.get("structured", {}).get("canonical_statement", "")
        if st == "The system shall.":
            stub_exact += 1
        if st.endswith("shall."):
            ends_shall += 1
        s_low = r.get("sentence", "").lower()
        if "{code" in s_low or "{noformat" in s_low:
            markup_hits += 1
        reasons = r.get("priority_reasons", [])
        r_join = " | ".join(reasons)
        if "distribution guard" in r_join:
            guard_demotions += 1
        if (r.get("domain_overrides") or {}).get("override") is True:
            overrides += 1
        if r.get("priority") == "HIGH" and (reasons == ["No priority signals detected"] or not reasons):
            unexplained_high += 1
        confs.append(float(r.get("confidence", 0.0)))

    malformed_groups = [
        g.get("group_name", "")
        for g in groups
        if any(ch in g.get("group_name", "") for ch in ("'", '"', "[", "]", "{", "}"))
    ]
    sil_vals = [g.get("silhouette_score") for g in groups if g.get("silhouette_score") not in (None, 0.0)]

    return {
        "n_groups": len(groups),
        "n_multi_member_clusters": len(multi),
        "n_singletons": len(single),
        "multi_member_total_reqs": sum(len(g["requirements"]) for g in multi),
        "multi_member_size_range": [min((len(g["requirements"]) for g in multi), default=0), max((len(g["requirements"]) for g in multi), default=0)],
        "silhouette_non_noise": float(sil_vals[0]) if sil_vals else 0.0,
        "n_requirements": len(reqs),
        "priority_counts": pri,
        "no_action": no_action,
        "no_feature": no_feature,
        "no_actor": no_actor,
        "stub_exact_the_system_shall": stub_exact,
        "ends_with_shall_dot": ends_shall,
        "markup_code_or_noformat_hits": markup_hits,
        "malformed_group_names": malformed_groups,
        "guard_demotions": guard_demotions,
        "overrides_logged": overrides,
        "unexplained_high": unexplained_high,
        "conf_min": min(confs) if confs else 0.0,
        "conf_median": float(pd.Series(confs).median()) if confs else 0.0,
        "conf_max": max(confs) if confs else 0.0,
    }


def main():
    out_dir = os.path.join(MODEL_DIR, "output")
    res_dir = os.path.join(ROOT_DIR, "Result Files")
    ner_dir = os.path.join(MODEL_DIR, "ner_model", "output", "model-best")
    clf_dir = os.path.join(MODEL_DIR, "requirement_classifier", "saved_model")
    if not os.path.isdir(ner_dir):
        raise FileNotFoundError(f"Reproducible NER checkpoint missing: {ner_dir}")

    t0 = time.time()
    pipeline = RequirementsEngineeringPipeline(
        classifier_dir=clf_dir,
        ner_model_dir=ner_dir,
        enable_llm_audit=False,
    )

    # 1. Worked E2E batch (10 sentences across 5 payloads)
    e2e_json = os.path.join(out_dir, "e2e_reproducible_results.json")
    e2e_md = os.path.join(out_dir, "e2e_reproducible_results.md")
    pipeline.run_json(
        json_payload=PAYLOAD,
        output_json=e2e_json,
        output_md=e2e_md,
        print_to_console=False,
    )
    e2e_summary = summarize_output(e2e_json)
    print("\n=== Reproducible E2E Summary ===", json.dumps(e2e_summary, indent=2))

    # 2. Apache Karaf 150-issue case study
    df = pd.read_csv(os.path.join(ROOT_DIR, "Dataset", "kafka_issues.csv"))
    comment_cols = [c for c in df.columns if c == "Comment" or c.startswith("Comment.")]

    sent_to_issue = {}
    issue_payloads = []
    for _, row in df.iterrows():
        key, payload = extract_issue_payload(row, comment_cols)
        issue_payloads.append(payload)
        flat_issue = pipeline.json_preprocessor.parse_to_text(payload)
        for s in pipeline.segment_sentences(flat_issue):
            sent_to_issue.setdefault(s, (key, str(row["Issue Type"]), str(row["Priority"])))

    karaf_json = os.path.join(out_dir, "karaf_reproducible_results.json")
    karaf_md = os.path.join(out_dir, "karaf_reproducible_results.md")
    pipeline.run_json(
        json_payload=issue_payloads,
        output_json=karaf_json,
        output_md=karaf_md,
        print_to_console=False,
    )
    karaf_summary = summarize_output(karaf_json)
    print("\n=== Reproducible Karaf Summary ===", json.dumps(karaf_summary, indent=2))

    # Persist clustering_log.json written by RequirementClusterer during the Karaf run
    if os.path.exists("clustering_log.json"):
        shutil.copy2("clustering_log.json", os.path.join(out_dir, "clustering_log_reproducible.json"))

    # Run 4-condition fixed-cascade ablation on karaf_reproducible_results.json & 18-item stress batch
    karaf_repro_ablation = run_ablation(
        lambda: load_as_clusters(karaf_json), "Karaf Reproducible Run"
    )
    urgent_sentences = [
        f"As an admin, I urgently need critical authentication service fix #{i} in production before release."
        for i in range(1, 13)
    ] + [
        f"System must export billing report #{i} within 2 seconds." for i in range(1, 3)
    ] + [
        f"Add minor dark mode theme option #{i}." for i in range(1, 5)
    ]
    stress_ablation = run_ablation(
        lambda: [
            {"cluster_id": idx, "cluster_name": f"Stress-{idx}", "requirements": [{"sentence": s, "grouped": {}, "structured": {"structured_statement": s, "requirement_type": "functional"}}]}
            for idx, s in enumerate(urgent_sentences)
        ],
        "Urgent Stress Batch",
    )
    abl_path = os.path.join(out_dir, "fixed_cascade_ablation.json")
    with open(abl_path, encoding="utf-8") as f:
        abl_all = json.load(f)
    abl_all["karaf_reproducible"] = karaf_repro_ablation
    abl_all["urgent_stress_18"] = stress_ablation
    with open(abl_path, "w", encoding="utf-8") as f:
        json.dump(abl_all, f, indent=2)
    res_abl = os.path.join(res_dir, "fixed_cascade_ablation.json")
    if os.path.isdir(res_dir):
        with open(res_abl, "w", encoding="utf-8") as f:
            json.dump(abl_all, f, indent=2)

    # 3. Export seeded 100-sentence detection eval sample (across accepted + rejected dedup sentences)
    import re
    dedup_pool = []
    seen_norm = set()
    for _, row in df.iterrows():
        key, payload = extract_issue_payload(row, comment_cols)
        flat_issue = pipeline.json_preprocessor.parse_to_text(payload)
        for s in pipeline.segment_sentences(flat_issue):
            norm = re.sub(r"\s+", " ", s.strip().lower())
            if norm and norm not in seen_norm:
                seen_norm.add(norm)
                clf_res = pipeline.classifier.predict(s)
                prob_req = float(clf_res["confidence"]) if clf_res["label"] == "Requirement" else (1.0 - float(clf_res["confidence"]))
                dedup_pool.append({
                    "issue_key": key,
                    "jira_type": str(row["Issue Type"]),
                    "jira_priority": str(row["Priority"]),
                    "pred_label": 1 if (clf_res["label"] == "Requirement" and clf_res["confidence"] >= pipeline.confidence_threshold) else 0,
                    "prob_requirement": round(prob_req, 4),
                    "sentence": s,
                })
    rng = random.Random(42)
    det_100 = rng.sample(dedup_pool, min(100, len(dedup_pool)))
    det_path = os.path.join(out_dir, "karaf_detection_eval_100_sample.csv")
    pd.DataFrame(det_100).to_csv(det_path, index=False, lineterminator="\n")

    # 4. Export seeded 50-item priority audit sample, 10 multi-member cluster purity sample, & security spotcheck
    with open(karaf_json, encoding="utf-8") as f:
        kdata = json.load(f)
    flat_rows = []
    multi_groups = []
    spot_rows = []
    spot_terms = ("ecdsa", "authentication", "accesscontrolexception", "cve-", "hibernate", "idle timeout", "jmxconnectorserver", "2fa", "spring security", "not tested any other", "no database connection")
    for g in kdata["requirement_groups"]:
        reqs = g["requirements"]
        if len(reqs) >= 4:
            multi_groups.append(g)
        for r in reqs:
            s = r["sentence"]
            meta = sent_to_issue.get(s, ("UNKNOWN", "", ""))
            row_obj = {
                "issue_key": meta[0],
                "jira_type": meta[1],
                "jira_priority": meta[2],
                "cluster_name": g.get("group_name", ""),
                "sentence": s,
                "clf_confidence": r.get("confidence", 0.0),
                "priority": r.get("priority", ""),
                "priority_score": r.get("priority_score", 0.0),
                "canonical_statement": r.get("structured", {}).get("canonical_statement", ""),
                "actors": "|".join(r.get("entities", {}).get("actors", [])),
                "actions": "|".join(r.get("entities", {}).get("actions", [])),
                "features": "|".join(r.get("entities", {}).get("features", [])),
                "reasons": " ; ".join(r.get("priority_reasons", [])),
                "domain_overrides": " ; ".join(r.get("domain_overrides", [])),
            }
            flat_rows.append(row_obj)
            if any(t in s.lower() for t in spot_terms) or meta[0] in ("KARAF-7839", "KARAF-7356", "KARAF-7366"):
                spot_rows.append({"group_id": g.get("group_id"), **row_obj, "raw_item": r})

    sample_50 = rng.sample(flat_rows, min(50, len(flat_rows)))
    audit_path = os.path.join(out_dir, "karaf_reproducible_audit_50_sample.csv")
    pd.DataFrame(sample_50).to_csv(audit_path, index=False, lineterminator="\n")

    sampled_clusters = rng.sample(multi_groups, min(10, len(multi_groups)))
    purity_rows = []
    for g in sampled_clusters:
        for r in g["requirements"]:
            meta = sent_to_issue.get(r["sentence"], ("UNKNOWN", "", ""))
            purity_rows.append({
                "group_id": g.get("group_id"),
                "group_name": g.get("group_name"),
                "cluster_size": len(g["requirements"]),
                "issue_key": meta[0],
                "sentence": r["sentence"],
            })
    purity_path = os.path.join(out_dir, "karaf_cluster_purity_sample.csv")
    pd.DataFrame(purity_rows).to_csv(purity_path, index=False, lineterminator="\n")

    spot_path = os.path.join(out_dir, "karaf_reproducible_spotcheck.json")
    with open(spot_path, "w", encoding="utf-8") as f:
        json.dump(spot_rows, f, indent=2)

    summary_all = {
        "elapsed_seconds": round(time.time() - t0, 2),
        "dedup_input_sentences": len(dedup_pool),
        "e2e_reproducible": e2e_summary,
        "karaf_reproducible": karaf_summary,
        "karaf_reproducible_ablation": karaf_repro_ablation,
        "urgent_stress_18_ablation": stress_ablation,
    }
    with open(os.path.join(out_dir, "karaf_reproducible_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary_all, f, indent=2)

    print(f"Saved det_100 -> {det_path}, purity -> {purity_path}, audit_50 -> {audit_path}, spotcheck -> {spot_path}")


if __name__ == "__main__":
    main()
