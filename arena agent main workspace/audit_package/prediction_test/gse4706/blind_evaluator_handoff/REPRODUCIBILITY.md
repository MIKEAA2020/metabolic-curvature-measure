# Predictor artifact reproducibility

This records the static-input reconstruction environment and the data needed to regenerate the locked covariates. It does **not** contain or execute the GSE4706 outcome analysis.

## Environment used for the P0 feature rebuild

- Python 3.13.18
- numpy 2.3.5
- pandas 2.2.3
- SciPy 1.17.1 (uses `scipy.optimize.linprog(method="highs")`)
- CobraPy 0.30.0 (model loading / stoichiometric extraction)

Versions are listed in `rebuild_requirements.txt`. With the included iJO1366 model, LP engine, and candidate score, `model_source/rebuild_p0_flux_features.py` was rerun successfully in this environment. It reproduced the deposited score to maximum absolute difference 9.0821572484856e-11 and regenerated the gene-level P0 flux controls. Pin these versions when checking numerical equality; a different SciPy/HiGHS build may alter last-bit solver results.

## M3D baseline feature

The handoff now includes `model_source/m3d_baseline_probe_expression.tsv.gz`, exactly the five WT_MOPS_glucose columns needed for this covariate (4,297 probes × 5 columns), rather than the full 112 MB M3D compendium. The subset is SHA-256 checked and can be mapped with the included probe annotation. `model_source/rebuild_m3d_baseline_expression.py` regenerates `m3d_baseline_expression.csv` without network access or any GSE4706 values. Its compact TSV round-trip differs from the direct archive parse by at most 3.6e-15 in the final expression values.

## What is deliberately not bundled

The GSE4706 series matrix contains the target ratios and is intentionally withheld from this package. It must be transferred separately by a custodian only after the evaluator confirms the protocol, predictor joins, and folds are frozen. The expected source is `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE4nnn/GSE4706/matrix/GSE4706_series_matrix.txt.gz` (SHA-256 `20c63edfdfd1619f2412ddfc7c34acaedc8ea88d8140cb3fa13e92cdbe0b3720`). The GPL534 probe-to-gene mapping and sample metadata needed to parse that matrix are included in this handoff.

No fitted analysis runner is currently part of the package. The plan is detailed enough to guide an independent analyst, but an executable runner and a final pre-outcome freeze of the remaining decision-rule ambiguities should be added before calling this a fully executable, self-contained evaluation kit.
