"""
compute_iaa_kappa.py
====================
Helper script for computing real Cohen's kappa once a human co-author fills in
the 3 blank Karaf audit sample CSVs in model/output/:
  - karaf_detection_eval_100_sample.csv (compare against karaf_detection_eval_100.csv)
  - karaf_cluster_purity_sample.csv     (compare against karaf_cluster_purity_audit.csv)
  - karaf_reproducible_audit_50_sample.csv (compare against karaf_reproducible_audit_50.csv)

Usage:
  python experiments_v2/compute_iaa_kappa.py --det <filled.csv> --pur <filled.csv> --pri <filled.csv>
"""

import argparse
import pandas as pd
from sklearn.metrics import cohen_kappa_score


def report_pair(name, orig_path, co_path, col):
    a = pd.read_csv(orig_path)[col].astype(int).values
    b = pd.read_csv(co_path)[col].astype(int).values
    assert len(a) == len(b), f"Length mismatch for {name}: {len(a)} vs {len(b)}"
    agree = float((a == b).mean())
    kappa = float(cohen_kappa_score(a, b))
    print(f"{name:22s} | n={len(a):3d} | raw_agreement={agree:.4f} | cohen_kappa={kappa:.4f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--det", help="Filled karaf_detection_eval_100_sample.csv")
    ap.add_argument("--pur", help="Filled karaf_cluster_purity_sample.csv")
    ap.add_argument("--pri", help="Filled karaf_reproducible_audit_50_sample.csv")
    args = ap.parse_args()

    if args.det:
        report_pair("Detection (n=100)", "model/output/karaf_detection_eval_100.csv", args.det, "gold_is_requirement")
    if args.pur:
        report_pair("Purity (n=125)", "model/output/karaf_cluster_purity_audit.csv", args.pur, "matches_dominant_topic")
    if args.pri:
        report_pair("Priority (n=50)", "model/output/karaf_reproducible_audit_50.csv", args.pri, "plausible")
    if not any((args.det, args.pur, args.pri)):
        print("Provide at least one filled co-author CSV via --det / --pur / --pri.")


if __name__ == "__main__":
    main()
