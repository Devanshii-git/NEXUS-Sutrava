# SUTRAVA Consolidated Evaluation Metrics Report

## Provenance
- **Git Commit (HEAD):** `bf3aa0c`
- **Seeds:** Classifier & 5-fold CV = `42`; Archived NER = `42`; Multi-seed NER = `[42, 123, 7, 100, 2024]` (`max_steps = 7,500`)
- **Run Dates:**
  - Original pipeline, Karaf Jira case study & Gemini baseline: `2026-09-07`
  - Archived single-run Linux NER (`n=592` docs): `2026-09-09`
  - Clean `48/12` split DistilBERT retrain (`n=100` test): `2026-12-09`
  - Fixed 3-layer cascade ablation (`n=206` historical + `n=18` stress): `2026-12-10`
  - 5-seed NER + Unrepaired Merged 5,472 ablation + Reproducible patched Karaf & E2E pipeline: `2026-12-13`

## 1. Requirement Detection (`n=100` Test Set)
| Model | Protocol | Accuracy | Precision | Recall | F1 (thr=0.50) | ROC-AUC | Additional |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **DistilBERT (Ours)** | `48/12` split -> untouched test | 0.9800 | 0.9800 | 0.9800 | 0.9800 | 0.9928 | AP = `0.9914`; oracle best-thr F1 = `0.9901` (`thr=0.49995`) |
| **TF-IDF + LR / LinearSVC / MNB** *(matched 60)* | `train.csv` (60) -> `test.csv` (100) | 0.6400 | 0.9375 | 0.3000 | 0.4545 | 0.8202 (LR) / 0.8198 (SVC) / 0.8200 (MNB) | Identical preds; McNemar `(63,35,1,1)` exact `p=1.08e-09`; oracle F1 = `0.8034` |
| **TF-IDF + LR / LinearSVC / MNB** *(matched 48)* | 48-row internal split -> `test.csv` (100) | 0.6300 | 1.0000 | 0.2600 | 0.4127 | 0.8186 (LR) / 0.8178 (SVC) / 0.8164 (MNB) | Identical preds; McNemar `(62,36,1,1)` exact `p=5.53e-10`; oracle F1 = `0.8000` |
| **Frozen SBERT (`all-MiniLM-L6-v2`) + LR** *(matched 60)* | `train.csv` (60) -> `test.csv` (100) | 0.7600 | 1.0000 | 0.5200 | 0.6842 | **0.9980** | McNemar `(75,23,1,1)` exact `p=2.98e-06`; oracle best-thr F1 = **`0.9899`** (`thr=0.4115`) |
| **Frozen SBERT (`all-MiniLM-L6-v2`) + LR** *(matched 48)* | 48-row internal split -> `test.csv` (100) | 0.7900 | 1.0000 | 0.5800 | 0.7342 | 0.9928 | McNemar `(77,21,2,0)` exact `p=6.60e-05`; oracle best-thr F1 = `0.9703` (`thr=0.4197`) |
| **TF-IDF + MNB** *(CV reference)* | 5-fold CV inside `test.csv` | 0.8500 ± 0.1061 | 0.9578 ± 0.0579 | 0.7400 ± 0.2302 | 0.8151 ± 0.1468 | 0.9298 (OOF) | McNemar `(83,15,2,0)` exact `p=0.0023` |
| **TF-IDF + Logistic Regression** *(CV reference)* | 5-fold CV inside `test.csv` | 0.8400 ± 0.1194 | 0.9244 ± 0.0735 | 0.7400 ± 0.2302 | 0.8068 ± 0.1581 | 0.9048 (OOF) | Identical OOF predictions to LinearSVC |
| **TF-IDF + LinearSVC** *(CV reference)* | 5-fold CV inside `test.csv` | 0.8400 ± 0.1194 | 0.9244 ± 0.0735 | 0.7400 ± 0.2302 | 0.8068 ± 0.1581 | 0.9028 (OOF) | Identical OOF predictions to LogReg |
| **Gemini 3.1 Flash Lite** | Zero-shot prompt | 0.8300 | 1.0000 | 0.6600 | 0.7952 | N/A | Hard binary YES/NO only (`gemini_baseline_results.json`) |

## 2. Named Entity Recognition (`max_steps = 7,500`, `n = 5` Seeds `{42, 123, 7, 100, 2024}`)
- **Clean Split (`4,722` train, 5/5 converged):** Test592 micro F1 = **0.9895 ± 0.0034** (macro `0.9899`) | Real/Formal (`n=92`, `0%` synth) = **0.8528 ± 0.0484** | Karaf OOD (`n=120`) = **0.2365 ± 0.0501**
- **Unrepaired Merged Split (`5,472` train = +250 noisy + 500 unrepaired boundary, 5/5 converged):** Test592 micro F1 = **0.9903 ± 0.0033** (macro `0.9906`) | Real/Formal (`n=92`) = **0.8639 ± 0.0459** | Karaf OOD (`n=120`) = **0.3279 ± 0.1162**
- **Repaired Merged Split (`5,472` train, 5/5 converged, `patience=0`):** Test592 micro F1 = **0.9898 ± 0.0028** (macro `0.9902`) | Real/Formal (`n=92`) = **0.8564 ± 0.0389** | Karaf OOD (`n=120`) = **0.2897 ± 0.0992**
- **Archived Single-Run Linux Checkpoint (`2026-09-09`, step `1,400`, seed `42`):** Span micro F1 = `0.9625` (`P=0.9603`, `R=0.9647`).
- **Token-Level Operating Point (`7,500`-step Unrepaired Merged `seed=42`, `confusion_matrix_ner_token.csv`):** Token Accuracy = **`0.9946`** (`16,340/16,428`); Macro Balanced Accuracy `(TPR + TNR)/2` = **`0.9960`** (weight manifest: `model/output/model_manifest.json`).

## 3. Reproducible Patched Pipeline, Audits & Prioritization Ablation (`2026-12-13`)
- **Apache Karaf Reproducible Bot-Filtered & Deduplicated Run (`n=646` of `840` unique inputs across 150 issues):** L1 only = `19 / 131 / 496`; Full Fixed 3-Layer = `46 / 154 / 446` (`7.1% HIGH`, `overrides=58`, `guard_demotions=0`, `unexplained_high=0`, `markup_hits=0`, `malformed_groups=0`, `silhouette=0.6629` across `44` multi-member clusters + `112` singletons).
- **Single-Author Karaf Audits (`karaf_audits_summary.json`):** Detection (`n=100`): `P=77.6%`, `R=96.7%`, `F1=0.8613`, `Acc=81.0%`; Cluster Purity (`10` clusters, `125` items): macro `87.3%` (cluster-bootstrap 95% CI `73.5%-98.0%`), micro `113/125 = 90.4%` (cluster-bootstrap 95% CI `79.0%-97.4%`); Priority Plausibility (`n=50`): `45/50 = 90.0%`.
- **Worked E2E Reproducible Batch (`n=6` detected of 10 sentences):** `1 / 3 / 2` (`guard_demotions=2`, enforcing `<=30%` cap on `int(6*0.30)=1` HIGH slot).
- **Urgent Synthetic Stress Batch (`n=18`):** L1 only = `0 / 14 / 4`; L1 + Arbitration (no guard) = `14 / 0 / 4`; Full Fixed 3-Layer = `5 / 9 / 4` (`overrides=14`, `guard_demotions=9`, `27.8% HIGH`, `unexplained_high=0`).
