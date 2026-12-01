# Outcome-withheld evaluator handoff

## Scope

This package contains the candidate score, outcome-free gene-level predictors and their compact source inputs, frozen operon folds/regulon memberships, GPL534 probe-to-ORF mapping, sample metadata, reconstruction scripts, environment record, checksums, and the conditional analysis plan.

## Outcomes withheld

The package contains **no GSE4706 expression ratios or outcome table**, manuscript score–outcome summaries, association estimates, or prediction results. `EVALUATOR_SECOND_STAGE_INPUTS.md` specifies the exact target file and checksum for a separate second-stage transfer after the evaluator confirms the protocol and predictor joins/folds are frozen. This staged process has not yet been performed.

## Provenance boundaries

- Candidate score is byte-identical to the public repository V7 P0 file. The manuscript discusses the deposited reference score, but no separate standalone v35 score CSV was recovered for direct comparison; see `candidate_score_identity_audit.json`.
- Dataset/assay overlap is strongly disfavored: M3D Build 6 is single-channel Affymetrix; GSE4706 uses the two-channel spotted GPL534 platform and a distinct Franchini/Egli study. The M3D baseline labels/conditions differ as well. The residual limit is that M3D provides no GSM crosswalk, so exact biological-aliquot reuse across platforms cannot be categorically ruled out. See `provenance_nonoverlap_audit.json`.
- The original analyst downloaded the GEO matrix and saw a few raw values on a public GSM page during feasibility work, but never joined outcomes to predictors or ran association/prediction. This can blind a fresh evaluator to manuscript outcome summaries; it is not full data blinding or prospective preregistration.

## Readiness

Static predictors and their compact predictor inputs can be rebuilt from the included files. This is **not yet a complete end-to-end executable evaluation kit**: target ratios are withheld by design, no evaluation runner is included, and several go/no-go phrases still need operational definitions before outcome access (bootstrap specification, one-operon influence threshold, and calibration margin or removal of that gate). The plan is therefore conditional, not freeze-ready. Do not send target data until those items and the residual provenance caveat are accepted and documented.

See `LOCKED_ANALYSIS_PLAN.md`, `EVALUATOR_SECOND_STAGE_INPUTS.md`, `REPRODUCIBILITY.md`, and `HANDOFF_READINESS_AUDIT.json`. `SHA256SUMS.txt` covers all package files other than itself.
