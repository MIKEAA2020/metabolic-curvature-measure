# GSE4706 locked external-transfer screening plan

**Status: conditional, not yet freeze-ready.** The target, main predictors, panel, folds, and primary comparison are specified before any score–outcome join, but some decision rules still need operational definitions before target data are released (listed in §8). This assistant viewed a few raw values on one public GEO sample page and downloaded the series matrix during feasibility work, but has not joined outcomes to scores or computed any association/prediction. A fresh evaluator can be blind to the manuscript's prior score–outcome summaries; this is independent outcome-locked evaluation of public retrospective data, not prospective preregistration or a fully data-blinded experiment. Do not release the target file until the evaluator and protocol owner confirm all remaining rules are frozen.

## 1. Question and scope

Does the fixed, candidate P0 glucose-decline gene score improve prediction of gene-level transcript-response magnitude in the independent GSE4706 glucose-limited culture experiment, beyond pre-specified baseline predictors?

This is an external-transfer screening test under a different experimental protocol. GSE4706 does not report the measured glucose/oxygen uptake trajectory needed to claim a matched replication of the certified P0 path. It cannot establish an MCA coefficient, causal regulator mechanism, ambient Hessian, or path-specific mechanism. It contains only one study with 40-hour and 500-hour samples; therefore it cannot support condition-held-out validation across independent environments. The 500-hour samples are not a training split for the 40-hour samples.

## 2. Frozen cohort and panel

- Dataset: GSE4706, GEO samples GSM106337–GSM106342.
- Primary comparison: 40-hour glucose-limited culture versus batch glucose-excess control (three arrays).
- Separate secondary comparison: 500-hour glucose-limited culture versus batch control (three arrays); do not pool with the primary endpoint.
- Use the fixed 433-gene candidate P0 score panel. The platform maps 431 genes; `b4407` and `b4467` are excluded solely for lack of a platform probe. Do not redefine the panel from observed outcomes.
- The candidate file is byte-identical to the public repository artifact `download/deepseek_bridge/v7_P0_glucose_decline.csv` at commit `9085e1c57ce50915765e42c989642e3331471c5c`: same SHA-256, 433 rows/order, and all nine columns. The v35 manuscript reports matching its deposited reference scores, and its V7 section names the P0 trajectory; however, no separate standalone v35 score CSV was recovered for a direct file-to-file comparison. Thus exact identity to the public deposited artifact is certified; direct comparison to a distinct v35 artifact is not. See `candidate_score_identity_audit.json`.

## 3. Outcome construction

GEO reports `log10(Cy5/Cy3)`; Cy5 is the glucose-limited sample and Cy3 is the batch control. For each probe and array, convert to signed log2 fold change by multiplying the GEO log10 ratio by `log2(10)`. For genes with two mapped probes, average their signed ratios within array. Then average the signed gene-level ratios over the three biological arrays for that timepoint. The outcome is `log1p(abs(mean signed log2FC))`.

Do not average absolute values across replicates: that would count replicate noise as response magnitude. Use GEO's deposited ratios without between-array renormalization; report the untransformed signed means as a descriptive check, not as the primary outcome. Keep 40-hour and 500-hour outcomes distinct.

## 4. Predictors and comparison

- Primary score feature: retain zero-score genes. Encode the locked score with two fixed features: a nonzero indicator and `log10(kappa_mu)` for nonzero genes (set to zero for zero-score rows). This avoids dropping zero-score genes or choosing a post hoc pseudocount.
- Baseline model M0: intercept plus (i) maximum absolute associated-reaction flux over the locked P0 path and (ii) baseline expression from the WT MOPS-glucose reference used in the manuscript. The flux comparator has been independently rebuilt in `model_source/model_features.csv`; the five-column baseline-expression feature has been recovered from the M3D Build 6 archive and is in `m3d_baseline_expression.csv`. GPR class is a sensitivity model only, and only if the exact pre-existing annotation can be recovered without outcome-driven remapping.
- Score-augmented model M1: M0 plus the two fixed score features.
- Required pre-analysis gates: recover/verify the P0 flux-derived comparator and independent baseline-expression vector, and verify all gene joins. If either comparator cannot be reconstructed reproducibly, stop rather than silently drop it or substitute the GSE Cy3 denominator, which is algebraically coupled to the fold-change outcome.
- Total path flux movement and growth are not gene-level predictors in this single-condition comparison: each is constant across genes. Do not add them as if they controlled gene-to-gene prediction. They can be reported as protocol/context descriptors if available.

## 5. Evaluation and dependence

For the 40-hour primary endpoint, compare M0 and M1 using the frozen five-fold outer split in `frozen_gene_groups_folds.csv`, grouped by the operon field from PRECISE `gene_info.csv` (public repository commit `9085e1c57ce50915765e42c989642e3331471c5c`), with no random gene-row split. All 433 panel genes map to an operon annotation. Fold is `int(first 8 hex digits of SHA256(UTF-8 operon_group), 16) modulo 5`; the frozen file and audit are outcome-independent. Regulator memberships are overlapping; the frozen PRECISE TRN edge map in `frozen_regulon_edges.csv` is for sensitivity analysis only, not a partition. Fit the same unregularized linear model in each training fold; standardize continuous predictors from training-fold statistics only. No hyperparameter search, feature selection, threshold tuning, or outcome-informed redefinition of groups. Prior work found very high rank agreement between the score and flux burden, so do not interpret their fitted coefficients as separable mechanisms. An outcome-free diagnostic using the frozen folds, training-only scaling for continuous predictors, and the unscaled nonzero indicator finds full rank in all folds and M1 condition numbers 12.6–15.9 (`predictor_design_conditioning_audit.json`). Report these diagnostics; they do not establish mechanistic separation. If the actual fit is singular, stop and resolve data/code integrity before looking at performance.

Primary metric: paired out-of-fold MSE difference on the transformed outcome, `MSE(M0) - MSE(M1)`; positive favors the score. Also report out-of-fold MAE, calibration slope/intercept, Spearman association, and the same metrics by timepoint. Obtain uncertainty by paired resampling of operon clusters, keeping genes within a cluster together. Provide a regulon-cluster sensitivity if a frozen, traceable regulon map is available; overlapping regulons are not to be forced into a single arbitrary partition.

This evaluates generalization to held-out gene/operon groups within one external study, not generalization to held-out conditions or studies.

## 6. Decision rule

Call this a positive screening result only if the paired cluster-bootstrap 95% interval for the primary 40-hour out-of-fold MSE improvement is entirely above zero, the result is not driven by one operon cluster, and calibration is not materially worse than M0. Report the 500-hour comparison separately; it is supportive/discordant evidence, not a second independent study. Do not claim mechanism from either result.

A positive screen is not sufficient by itself for wet-lab commitment: require a second independent cohort or a genuinely matched prospective perturbation with measured uptake conditions. A null or unstable result is a no-go for escalating this score to a regulator/MCA mechanism experiment on the basis of transcript prediction alone.

## 7. Remaining gates and provenance cautions

1. **Resolved at the public-source level:** exact rowwise identity to the public V7 P0 artifact is certified. The manuscript references the deposited score, but a separate standalone v35 score file was not available for direct comparison. See `candidate_score_identity_audit.json`.
2. The gene-level P0 flux comparator has been reconstructed outcome-free and is included in `model_features.csv`.
3. The M3D Build 6 WT_MOPS_glucose reference has been recovered outcome-free from exactly five pre-specified columns; its archive SHA-256 and coverage are recorded in `m3d_baseline_expression_audit.json`. This is the manuscript's stated baseline feature, not the GSE4706 Cy3 denominator.
4. Operon folds and the overlapping regulon edge list are frozen in the accompanying CSVs; provenance, hashes, and fold counts are in `frozen_grouping_audit.json`.
5. **Strong evidence against dataset-level overlap, but no absolute aliquot-level proof.** M3D Build 6 is a single-channel Affymetrix compendium; GSE4706 is on GPL534, a two-channel MWG spotted-oligonucleotide platform. GEO identifies GSE4706 as Franchini/Egli (2006), while the M3D baseline chips are curated as WT_MOPS_glucose and list Allen TE; the condition records differ materially. A scan of all M3D chip/feature metadata found no GSE4706/GSM or Franchini/Egli identifiers. The M3D archive lacks a GSM crosswalk, and the baseline description notes possible internal overlap with Blattner carbon-source-foraging chips, so exact reuse of a biological aliquot across platforms cannot be categorically excluded. Evidence, source URLs, and this boundary are recorded in `provenance_nonoverlap_audit.json`.
6. Before any outcome join, run final integrity checks on the frozen predictor roster and groups; the score identity is already certified. Do not silently alter features, panel, annotation, or folds.

Exact identity to the public V7 P0 source artifact is resolved; direct file-to-file comparison with a distinct v35 score artifact remains unavailable because none was recovered. Dataset-level overlap between GSE4706 and M3D is strongly disfavored by distinct platforms, study provenance, conditions, and metadata, but biological-aliquot reuse cannot be categorically excluded. Do not run predictive analysis in this session; a fresh evaluator should receive outcomes only after accepting this residual limit and the protocol is fully operationalized.

## 8. Freeze items before target release

The following phrases in §5–6 are not yet executable decision rules. Resolve and record them before the evaluator receives the series matrix; do not settle them after seeing results.

1. **Cluster bootstrap:** specify number of replicates, resampling unit/weighting, and whether uncertainty is conditional on the fixed out-of-fold predictions or refits the full grouped-CV pipeline in each bootstrap replicate.
2. **One-operon influence:** define the exact influence diagnostic and the threshold that constitutes “driven by one operon.”
3. **Calibration gate:** either set a justified non-inferiority margin for slope/intercept or remove “not materially worse” as a go/no-go criterion and report calibration descriptively.
4. **Runner and numerical behavior:** supply a runnable implementation for the locked transformations, foldwise fitting, OOF metrics, and cluster uncertainty, with tests on synthetic outcomes only. Do not tune the implementation on GSE4706 outcomes.

The predictor-only design condition check is already supplied and full-rank, but it does not resolve the three statistical decision-rule choices above.
