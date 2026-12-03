# Audit 1 working evidence (not a release)

This directory preserves the Audit 1 adjudication and generated analysis evidence before any removal of the reclonable inspection checkout. It is working material only; no manuscript edits are included. The target manuscript remains the local `audit_package/journal_manuscript_v37_audit_implemented.tex`.

- `v8_definition_peak/`: results using the manuscript's per-reaction maximum over sampled second-difference stencils and per-gene maximum over associated reactions. This is the definition-correct run.
- `v8_sum_stencils_superseded/`: outputs from the earlier sum-over-stencils implementation, retained as provenance only; do not treat its score deviation/count outputs as the manuscript-defined metric.
- `scripts/`: portable copies of the rerun and diagnostic scripts; they resolve data paths relative to the repository root, and V8 output paths are isolated to this evidence directory.
- `diagnostics/diagnose_tb4.log`: flux-vector comparison; the largest TB4 difference is GLCtex_copy1. This alone does not measure per-gene score deviation.
- `branch_reconstruction/`: V17 branch-threshold sensitivity log and the input data needed for rerun. Results: D*=9, 60.88% observed share, permutation p=0.0181; d*=6, 66.69%, p=0.2703; d*=10, 60.87%, p=0.0047; d*=16, 50.57%, p=0.0004 (10,000 permutations). This makes the S3 omission of d*=6 and 10 material to documenting the sensitivity range.
- `WORKSPACE_RECOVERY_INVENTORY.*`: restored-path inventory and hashes for baseline files recovered from `/tmp/arena-workspace/hydrate.zip`.
- `AUDIT1_ADJUDICATION_WORKING.md`: findings, evidence and proposed corrections; proposals only, not manuscript edits.

The recovered inspection checkout's deleted descriptor and superseded tracked V8 files/script have been restored to `HEAD`. The remaining untracked scratch extraction and generated artifacts are separately represented here. The Audit 1 evidence is pushed to GitHub on branch `audit/audit1-recovery-2026-12-01`, and the remote ref was verified against the pushed commit. The workspace copy remains here. The inspection checkout may now be removed as reclonable, but the hydration archive is retained as the source for the six baseline versions that differ from current files. No Dropbox action was taken. This is not the curated `audit_package/v37_release` subtree and is not a manuscript release.
