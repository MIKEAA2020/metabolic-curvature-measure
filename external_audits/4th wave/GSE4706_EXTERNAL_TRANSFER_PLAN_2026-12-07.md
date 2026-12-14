# GSE4706 external-transfer analysis: post hoc specification

**Specification date:** 2026-12-07\
**Target:** the existing GSE4706 GPL534 series matrix in the repository\
**Status:** retrospective and exploratory; not blinded, preregistered, prospective, or a matched-condition replication. The rules below support reproducibility, not confirmatory inference.

## Question and estimand

Does the current repository snapshot of the iJO1366 P0 glucose-decline gene score improve prediction of transcript-response magnitude in the separate GSE4706 glucose-limited culture study, beyond a predeclared model containing maximum associated-reaction flux burden and baseline expression?

This test targets one external study and generalization to held-out operon groups within that study. It does not test whether transcription tracks changes in metabolic-control coefficients, establish causality, validate a crease mechanism, identify a matched uptake trajectory, or validate cross-species/metabolite-memory conjectures.

## Frozen inputs and panel

- Predictor panel: the 433 genes in `candidate_score_identity_audit.json`. The score input is the current repository snapshot of `download/deepseek_bridge/v7_P0_glucose_decline.csv`; its SHA-256 is recorded in the result. The historical identity audit records an earlier P0 file hash (`8c9e49798d21439acd56917366030aab3fc407f13af49f20c4083f012a020f55`), so it is not treated as the current file's hash. The evaluator checks the current 433-row vector against the outcome-free `model_features.csv` rebuild and fails if the maximum score difference exceeds `1e-8`. Keep the roster fixed; do not add genes or redefine it from expression outcomes.
- The GPL534 mapping lacks probes for `b4407` and `b4467`; analyze the 431 pre-mapped panel genes with available probes and report these two exclusions. Do not impute them.
- Use the frozen five-fold operon-group file. Keep all genes of an operon in one outer fold. No gene-row random split.
- The model-derived burden and baseline-expression controls are the frozen columns in `model_features.csv` and `m3d_baseline_expression.csv`.

## Outcome construction

Use the GEO-deposited log10(Cy5/Cy3) ratios as supplied. For each mapped probe and array, convert to signed log2 fold change by multiplying by `log2(10)`. Average multiple mapped probes for a gene within an array, then average the signed gene ratios across the three biological arrays at each time point. The outcome is `log1p(abs(mean signed log2FC))`. Keep 40-hour and 500-hour contrasts separate. Do not average absolute values across replicates and do not re-normalize between arrays. Missing probe values remain missing; there is no outcome-driven imputation.

## Models and cross-validation

- **Controls-only model:** intercept + training-fold-standardized maximum absolute associated-reaction flux on the locked P0 path + training-fold-standardized M3D WT_MOPS_glucose baseline expression.
- **Score-augmented model:** controls-only model + an unscaled nonzero-score indicator + `log10(kappa_mu)` for nonzero genes, standardized using the nonzero training genes in that fold. Zero-score genes retain a predictor value of exactly zero; nonzero held-out genes use the training nonzero mean and scale. The indicator is unscaled.
- Fit ordinary least squares independently within each frozen outer fold. No tuning, feature selection, post hoc thresholding, or outcome-informed fold changes. Stop and report a data-integrity failure if any training design is rank deficient.
- Apply the same pipeline separately to the 40-hour primary and 500-hour secondary outcomes.

## Outcomes and uncertainty

Primary metric: paired out-of-fold mean-squared-error improvement `MSE(controls-only) - MSE(score-augmented)`; positive favors adding the score. Report MSE, MAE, calibration intercept/slope, Spearman correlation, and the corresponding 500-hour metrics descriptively.

For the primary uncertainty interval, use a 10,000-replicate operon-cluster bootstrap (seed `20261207`) of the paired held-out gene losses, conditional on the fixed out-of-fold predictions. Sample operon groups with replacement and retain every gene in each sampled group. The percentile 95% interval is descriptive cluster-resampling uncertainty; it does not include fold/model refitting or between-study variation.

Define “not driven by one operon” as follows: recompute the paired out-of-fold MSE improvement after removing each operon group in turn. The positive-screen gate passes this condition only if every leave-one-operon-out improvement is strictly positive. Calibration is reported descriptively and is not a go/no-go gate.

Call the primary screen positive only if the cluster-bootstrap 95% interval lies wholly above zero and the leave-one-operon-out gate passes. This is an explicitly narrow screening rule, not a claim of prospective predictive validity.

## Pre-fit missingness amendment (frozen before predictor–outcome fitting)

A probe-availability audit of the 433-gene roster found missing array values: at 40 hours, 135 genes have three valid gene-level arrays, 101 have two, 122 have one, and 75 have none; at 500 hours, the corresponding counts are 193, 229, 4, and 7. The availability counts themselves were computed without comparing scores to outcomes. However, a preceding preliminary runner attempt had already fitted three of five folds under the initial all-three-arrays rule and then stopped on a rank-deficient later fold. Thus the availability rule below was not frozen before all outcome exposure. To avoid imputing missing measurements and to avoid treating a single array as a replicated gene response, include a gene at a time point only when at least two of its three array-level gene means are observed. Average the available signed values for those two or three arrays, then apply `log1p(abs(mean))`. Apply this rule separately at 40 and 500 hours and report the resulting panel sizes and replicate coverage. This quality rule supersedes the otherwise ambiguous phrase “average over the three arrays” above; all other frozen decisions remain unchanged.

## Disclosure and validation boundary

The target matrix is already present in the workspace and is public GEO data. Earlier feasibility work had recorded that a few raw GSM106337 values were visible. In this workflow, the first score-linked runner attempt then fitted the first three of five folds under an initial three-array eligibility rule before stopping on a rank-deficient later fold; after availability rules were revised, the complete analysis was run. Accordingly this result is exploratory and post hoc, not blinded or preregistered, and the stated gate is descriptive rather than confirmatory. Any confirmatory inference requires a genuinely untouched external dataset or prospective cohort. The M3D baseline and GSE4706 are on different platforms and have distinct study/condition metadata, but existing provenance work cannot categorically exclude reuse of a biological aliquot. GSE4706 provides no measured uptake trajectory for matching the P0 path. These constraints are part of the result, not post hoc reasons to reinterpret it.
