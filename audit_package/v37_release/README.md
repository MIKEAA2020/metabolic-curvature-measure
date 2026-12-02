# v37 audit working package (not a final release)

This directory contains the current staged v37 manuscript and audit artifacts on branch `audit/v37-working-package-2026-12-02`. It is a **working package**, not a publication, tagged release, or claim that all analyses have been independently reproduced.

The current manuscript TeX/PDF and bibliography are byte-pinned in `PACKAGE_SHA256.txt`. The latest proof-audited build is 47 A4 pages; `v37.pdf` is a short-name copy of `journal_manuscript_v37_audit_implemented.pdf`. The complete proof-coverage and scientific-content-preservation records are `V37_PROOF_COMPLETENESS_AUDIT.md` and `V37_CONTENT_PRESERVATION_AUDIT.md`. Build details and hashes are in `V37_LATEST_VALIDATION_LOG.txt`. The reaction-level 8x reference-path D2 ledger and its scope/provenance note are also staged here. A separate GSE4706 candidate external-transfer input kit is under `prediction_test/gse4706/`; it is pre-outcome only, not blinded, not matched, and has no predictive result.

Key adjudications: the overlap/order Spearman test uses 160 genotype pairs, not the separate 66-pair order-rule subset; Eno's off-event D2 block shifts into the event set at the pre-existing 1e-5 support threshold, but event labels are non-nested; the M3D max-over-four endpoint reproduces exactly and mean/median absolute alternatives retain positive association, while signed terminal response is negative. TRN/iModulon leave-one-group-out checks are descriptive, not cluster-robust inference.

Fresh checks: structural verification passed; the prior 20 targeted checks and 16 incremental adjudication assertions pass; build-input check resolved eight files. The independent 16-triangle witness check passed. The raw-BiGG GLPK cross-check matches selected outputs within 1e-6, but stage-3 active-bound masks differ; no global numerical-solver equivalence claim is made.

**Not complete:** the v37-specific 372-check suite, overlap-aware dependence intervals, flux-/subsystem-matched analyses, regulon join/output provenance, complete exact claim-to-artifact crosswalk, and frozen release gate. No final release is claimed.
