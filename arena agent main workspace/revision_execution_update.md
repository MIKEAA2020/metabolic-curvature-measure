# Follow-up execution update — 2026-12-01

The initial repository-scan note correctly flagged E25/E27 metric provenance but left the highest-value checks unfinished. They have now been completed in dependency order; no user-supplied data were needed.

## Completed this pass

1. **Locked V6 score reanalysis:** Joined `log10(kappa_mu)` to E25, E27 and E26 per-gene outcomes and recomputed Pearson/Spearman, nominal p-values, and row-bootstrap intervals. Historical E22 metric comparisons were retained as controls. Results: `e25_e27_locked_kappamu_reanalysis.json`.
2. **Outcome reconstruction:** GSE64021 starvation outcomes rebuilt from processed TPM tables; Schmidt S8 stationary outcomes rebuilt from supplementary ratios and S6 mapping. Matched values reproduce deposited tables to max absolute difference `1.78e-15`: `processed_outcome_validation.json`.
3. **M3D reproduction:** Downloaded the published M3D Build 6 archive, verified archive SHA-256 `e73088f7b9318dd592a9790683fa1255c0dfc38f7813ff2a744ee2dd73fa976e`, and independently rebuilt M3D switch/stress/stationary outcomes. The M3D switch/stress outcomes match deposited values to ≤`4.45e-16`: `m3d_outcome_validation.json`.
4. **Dependence sensitivity:** Operon-block bootstrap and equal-operon estimates: primary exhaustion `r=.395`, cluster CI `[.281,.503]`, equal-operon `r=.344`, CI `[.250,.435]`; GSE starvation MAX `r=.231`, cluster CI `[.006,.431]`, equal-operon `r=.141`, CI `[-.044,.327]`; PRECISE MAX `r=-.044`, cluster CI `[-.205,.138]`; Schmidt protein `r=-.093`, cluster CI `[-.217,.040]`. Results: `operon_dependence_sensitivity.json`.
5. **Feasible covariates:** In-sample OLS includes baseline expression, reaction counts and GPR class, with operon-cluster SEs. The score remains positively associated, but against old E22 `kappa_V` its incremental in-sample R² is small (`.541` to `.545`) and the scores are highly correlated (Spearman `.932`, two-score VIF ≈`38`). It is not held-out validation: `primary_covariate_incrementality.json`.
6. **Math verification:** Re-ran the Alexandrov bridge battery; in the upper-bound max-flow example, fan area `.235000000` agrees with the dual-face projection `.235000068`. A separate lower/upper-bound LP test checks the corrected dual-gradient formula against finite differences, max error `6.6e-12`: files under `revision_reproducibility/download/alexandrov_bridge/`.
7. **Separate v25 manuscript fork:** Created `audit_package/journal_manuscript_v25_empirical_reconciliation_draft.tex` and a v25 reference file. Corrected the dual-face gradient map, removed the unproved scalar-to-vector TV extension, reconciled same-score E25/E27 claims, softened the platform-wide conclusion, and changed protein language to observational/inconclusive. v22, v23 and v24 were left unchanged.
8. **Quality gate:** v25 structural check passes for braces, environments, duplicate labels and citations; abstract is 227 words. No LaTeX engine is installed, so PDF compilation remains outstanding.

## Current interpretation

- The primary within-panel transcript association survives operon-block sensitivity and coarse baseline/topology/GPR adjustment. It remains association evidence, not causation or independent prediction.
- Same-score transfer is mixed, not uniformly null: M3D switch MAX `r=.206` (n=424), GSE64021 carbon-starvation MAX `r=.231` (n=239), GSE heat-shock MAX `r=.362` (n=239), versus PRECISE carbon-switch MAX `r=-.044` (n=424). GSE response maxima are selected over time and the study uses pooled cultures; its operon-mean carbon interval crosses zero. This weakens a microarray-only explanation but does not establish platform-invariant performance.
- Schmidt protein change remains inconclusive around zero (`r=-.093`, n=358; operon CI includes zero); it is not evidence of equivalence or a buffering mechanism. PaxDb baseline abundance is associated (`r=.339`, n=419) but is cross-sectional.
- Full primary solver regeneration, event decomposition, growth/centrality/regulon controls, global selector uniqueness/continuity certificates, and LaTeX compilation are still open. See `revision_execution_plan.md` for the next tasks in order.
