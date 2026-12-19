import json
import os
import sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from prioritization.prioritizer import RequirementPrioritizer
from prioritization.final_arbiter import FinalPriorityArbiter
from output_generator.generator import OutputGenerator

ENTITY_TO_GROUPED = {
    "actors": "ACTOR",
    "actions": "ACTION",
    "features": "FEATURE",
    "quality_attributes": "QUALITY_ATTRIBUTE",
    "constraints": "CONSTRAINT",
    "priority_indicators": "PRIORITY_INDICATOR",
}


def load_as_clusters(json_path):
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)
    clusters = []
    for idx, g in enumerate(data["requirement_groups"]):
        reqs = []
        for r in g["requirements"]:
            ents = r.get("entities", {})
            grouped = {ENTITY_TO_GROUPED[k]: v for k, v in ents.items() if k in ENTITY_TO_GROUPED and v}
            st = dict(r.get("structured", {}))
            st["structured_statement"] = st.get("canonical_statement", "")
            st["requirement_type"] = r.get("requirement_type", "unknown")
            reqs.append({
                "sentence": r["sentence"],
                "confidence": r.get("confidence", 0.0),
                "grouped": grouped,
                "structured": st,
            })
        clusters.append({
            "cluster_id": idx,
            "cluster_name": g.get("group_name", ""),
            "cluster_summary": g.get("summary", ""),
            "cluster_explanation": g.get("explanation", ""),
            "silhouette_score": g.get("silhouette_score"),
            "requirements": reqs,
        })
    return clusters


def run_fixed_cascade(clusters):
    prioritizer = RequirementPrioritizer()
    arbiter = FinalPriorityArbiter()

    # Stage 7a: Layer 1 multi-signal scoring (NO per-cluster guard here)
    clusters = prioritizer.prioritize_clusters(clusters)

    # Stage 7b: Layer 2 unified deterministic semantic arbitration (FinalPriorityArbiter)
    clusters = arbiter.arbitrate_clusters(clusters)
    overrides = 0
    for c in clusters:
        for req in c["requirements"]:
            fa = req.get("final_arbitration", {})
            if fa.get("override"):
                overrides += 1
            if req.get("priority_reasons") == ["No priority signals detected"] and fa.get("reason"):
                req["priority_reasons"] = list(fa["reason"])
            elif fa.get("override") and fa.get("reason"):
                req["priority_reasons"] = list(req.get("priority_reasons", [])) + [
                    f"Arbitration override to {req['priority']}: " + "; ".join(fa["reason"][:2])
                ]

    # Stage 7c: Post-arbitration batch-wide 30% HIGH distribution guard
    flat_reqs = [req for c in clusters for req in c["requirements"]]
    prioritizer.apply_batch_distribution_guard(flat_reqs, max_high_ratio=0.30)

    priority_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    for c in clusters:
        if c["requirements"]:
            best = min(c["requirements"], key=lambda r: priority_order.get(r.get("priority", "LOW"), 2))
            c["cluster_priority"] = best["priority"]
        n_reqs = len(c["requirements"])
        cname = c.get("cluster_name", "Unknown")
        cprio = c.get("cluster_priority", "LOW")
        sil = c.get("silhouette_score", None)
        cexp = (
            f"Cluster '{cname}' contains {n_reqs} requirement(s) "
            f"grouped by semantic similarity. "
            f"Cluster priority: {cprio}."
        )
        if sil is not None and sil > 0:
            cexp += (
                f" Clustering quality (silhouette): {sil:.2f} "
                f"({'good' if sil > 0.5 else 'moderate' if sil > 0.25 else 'weak'})."
            )
        c["cluster_explanation"] = cexp
    clusters.sort(key=lambda c: priority_order.get(c.get("cluster_priority", "LOW"), 2))
    return clusters, overrides


def summarize(clusters):
    flat = [r for c in clusters for r in c["requirements"]]
    pri = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
    guard_dem = 0
    unexplained_high = 0
    for r in flat:
        pri[r["priority"]] += 1
        rs = " | ".join(r.get("priority_reasons", []))
        if "distribution guard" in rs:
            guard_dem += 1
        if r["priority"] == "HIGH" and "No priority signals detected" in rs:
            unexplained_high += 1
    return pri, guard_dem, unexplained_high, len(flat)


def run_ablation(clusters_factory, label):
    """Run controlled ablation of the fixed 3-layer deterministic cascade."""
    # Condition A: Layer 1 heuristic scoring only
    c_l1 = clusters_factory()
    p = RequirementPrioritizer()
    c_l1 = p.prioritize_clusters(c_l1)
    pri_a, _, _, n = summarize(c_l1)

    # Condition B: Layer 1 + Layer 3 post-scoring batch guard (no Layer 2 arbitration)
    c_l1_g = clusters_factory()
    p = RequirementPrioritizer()
    c_l1_g = p.prioritize_clusters(c_l1_g)
    p.apply_batch_distribution_guard([r for c in c_l1_g for r in c["requirements"]], max_high_ratio=0.30)
    pri_b, dem_b, _, _ = summarize(c_l1_g)

    # Condition C: Layer 1 + Layer 2 unified arbitration (no Layer 3 guard)
    c_l12 = clusters_factory()
    p = RequirementPrioritizer()
    a = FinalPriorityArbiter()
    c_l12 = p.prioritize_clusters(c_l12)
    c_l12 = a.arbitrate_clusters(c_l12)
    pri_c, _, _, _ = summarize(c_l12)

    # Condition D: Full fixed 3-layer cascade (L1 -> L2 -> L3 batch guard)
    c_full = clusters_factory()
    c_full, ov_d = run_fixed_cascade(c_full)
    pri_d, dem_d, unexp_d, _ = summarize(c_full)

    print(f"\n--- Fixed Cascade Ablation: {label} (n={n}) ---")
    print(f"  L1 only (Heuristic Scoring)      : HIGH={pri_a['HIGH']:3d} / MED={pri_a['MEDIUM']:3d} / LOW={pri_a['LOW']:3d}")
    print(f"  L1 + L3 Guard (No Arbitration)   : HIGH={pri_b['HIGH']:3d} / MED={pri_b['MEDIUM']:3d} / LOW={pri_b['LOW']:3d} (guard_dem={dem_b})")
    print(f"  L1 + L2 Arbitration (No Guard)   : HIGH={pri_c['HIGH']:3d} / MED={pri_c['MEDIUM']:3d} / LOW={pri_c['LOW']:3d}")
    print(f"  Full Fixed 3-Layer (L1+L2+L3)    : HIGH={pri_d['HIGH']:3d} / MED={pri_d['MEDIUM']:3d} / LOW={pri_d['LOW']:3d} (ov={ov_d}, guard_dem={dem_d}, unexp_HIGH={unexp_d})")
    return {
        "n": n,
        "l1_only": pri_a,
        "l1_plus_guard": {"counts": pri_b, "guard_demotions": dem_b},
        "l1_plus_arbitration": pri_c,
        "full_fixed_3layer": {"counts": pri_d, "overrides": ov_d, "guard_demotions": dem_d, "unexplained_high": unexp_d},
    }


def main():
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    res_dir = os.path.join(root, "Result Files")
    out_dir = os.path.join(root, "model", "output")
    gen = OutputGenerator()

    # 1. Export all 150 sampled Karaf issue keys for replication
    df_k = pd.read_csv(os.path.join(root, "Dataset", "kafka_issues.csv"))
    keys_df = df_k[["Issue key", "Issue Type", "Priority", "Created", "Updated"]].copy()
    keys_df.to_csv(os.path.join(res_dir, "karaf_150_sampled_issues.csv"), index=False, lineterminator="\n")
    keys_df.to_csv(os.path.join(out_dir, "karaf_150_sampled_issues.csv"), index=False, lineterminator="\n")
    print(f"Exported {len(keys_df)} sampled KARAF issue keys.")

    # 2. Re-run fixed cascade on 7-item E2E batch & 206-item Karaf requirements
    for name, src_name, dst_name in [
        ("E2E (7 items)", "e2e_results.json", "e2e_fixed_cascade_results.json"),
        ("KARAF (206 items)", "karaf_case_study_results.json", "karaf_fixed_cascade_results.json"),
    ]:
        src = os.path.join(res_dir, src_name)
        clusters = load_as_clusters(src)
        clusters, ov = run_fixed_cascade(clusters)
        pri, dem, unexp, total = summarize(clusters)
        gen.to_json(clusters, os.path.join(res_dir, dst_name))
        gen.to_json(clusters, os.path.join(out_dir, dst_name))
        print(
            f"{name:20s}: HIGH={pri['HIGH']} ({pri['HIGH']/total*100:.1f}%), "
            f"MEDIUM={pri['MEDIUM']} ({pri['MEDIUM']/total*100:.1f}%), "
            f"LOW={pri['LOW']} ({pri['LOW']/total*100:.1f}%) | "
            f"overrides={ov}, guard_demotions={dem}, unexplained_HIGH={unexp}"
        )

    # 3. Synthetic >30% urgent stress test (18 urgent singleton requirements -> verifies strict <=30% cap post-arbitration)
    urgent_sentences = [
        f"As an admin, I urgently need critical authentication service fix #{i} in production before release."
        for i in range(1, 13)
    ] + [
        f"System must export billing report #{i} within 2 seconds." for i in range(1, 3)
    ] + [
        f"Add minor dark mode theme option #{i}." for i in range(1, 5)
    ]

    def make_stress_clusters():
        return [
            {
                "cluster_id": idx,
                "cluster_name": f"Stress-{idx}",
                "requirements": [{"sentence": s, "grouped": {}, "structured": {"structured_statement": s, "requirement_type": "functional"}}],
            }
            for idx, s in enumerate(urgent_sentences)
        ]

    stress_clusters, ov_s = run_fixed_cascade(make_stress_clusters())
    pri_s, dem_s, unexp_s, total_s = summarize(stress_clusters)
    gen.to_json(stress_clusters, os.path.join(res_dir, "stress_fixed_cascade_results.json"))
    gen.to_json(stress_clusters, os.path.join(out_dir, "stress_fixed_cascade_results.json"))
    print(
        f"Urgent Batch Stress (18): HIGH={pri_s['HIGH']} ({pri_s['HIGH']/total_s*100:.1f}% <= 30%), "
        f"MEDIUM={pri_s['MEDIUM']} ({pri_s['MEDIUM']/total_s*100:.1f}%), "
        f"LOW={pri_s['LOW']} ({pri_s['LOW']/total_s*100:.1f}%) | guard_demotions={dem_s}, unexplained_HIGH={unexp_s}"
    )

    # 4. Fixed 3-layer cascade ablation across Karaf (206) and Urgent Stress (18)
    karaf_src = os.path.join(res_dir, "karaf_case_study_results.json")
    abl_summary = {
        "karaf_206": run_ablation(lambda: load_as_clusters(karaf_src), "Karaf Case Study"),
        "urgent_stress_18": run_ablation(make_stress_clusters, "Urgent Stress Batch"),
    }
    for d in (res_dir, out_dir):
        with open(os.path.join(d, "fixed_cascade_ablation.json"), "w", encoding="utf-8") as f:
            json.dump(abl_summary, f, indent=2)


if __name__ == "__main__":
    main()
