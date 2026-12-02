# Frozen score-to-PRECISE regulon join inputs

`audit_v37_regulon_score_join.py` rebuilds the manuscript's top-quartile PRECISE regulon table and CRP activation/repression contrasts.

## Inputs and provenance

- `regulon_score_join_inputs/kappa_mu_locked_P0.csv`, SHA-256 `8c9e49798d21439acd56917366030aab3fc407f13af49f20c4083f012a020f55`. Locked P0 scores; copied from public source commit `9085e1c57ce50915765e42c989642e3331471c5c`, path `download/deepseek_bridge/v7_P0_glucose_decline.csv` in the source history. 433 rows; 424 positive scores.
- `regulon_score_join_inputs/TRN.csv`, SHA-256 `5442befe3771ea39ddc25b4f1f998a9eeaf5f40cbe1076e764465c975adedf3c`. PRECISE TRN annotation, source repository commit `c796b8907a00f36f4e951e5ce749a48ad583b92a`, `data/precise/data/TRN.csv`.
- `regulon_score_join_inputs/v17_insight_substantiation_reference.json`, SHA-256 `24ea203afa7ef44a8f038105c28f04db54143419951cfb1a2a7895acf7ce7456`. Historical reported summary, used only as a comparison target, not as a data input to the enrichment calculation.

## Procedure and reproduction

From `/home/user/audit_package`, run:

```bash
python audit_v37_regulon_score_join.py
```

The script applies the empirical 75th-percentile score cutoff with ties included, uses the 424 positive-score genes as the background, tests TRN regulons with at least eight background targets using one-sided Fisher exact tests, and applies Benjamini–Hochberg across the 31 eligible regulons. It separately reproduces the two CRP activation/repression Mann–Whitney comparisons and their two-test BH adjustment.

The run produced 110 top-quartile genes at cutoff `0.1218391499721348`, 31 testable regulons, and 11 sets with BH `q < 0.10`. The 12 stored historical top-regulon rows match exactly in counts and to floating precision in the result statistics. CRP activation: 29 targets, medians 0.6398 vs 0.0210, `p=0.0015851`, `q=0.0031703`; repression: 11 targets, medians 0.0345 vs 0.0215, `p=0.4336568`, `q=0.4336568`.

Outputs preserve a row-level per-gene score/annotation join, a long membership table, all 31 enrichment results with target IDs, and input/output hashes. This closes the numerical score-to-TRN join provenance gap for the regulon table. It does not address causal interpretation, overlapping-membership dependence, M3D probe exclusions, or whether the association is independent of flux burden.
