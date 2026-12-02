# v37 audit working package (not a final release)

This directory contains the current staged v37 manuscript and audit artifacts on branch `audit/v37-working-package-2026-12-02`. It is a **working package**, not a publication, tagged release, or claim that all analyses have been independently reproduced.

The current manuscript TeX/PDF are byte-pinned in `PACKAGE_SHA256.txt`. The PDF is 48 pages, rebuilt after the BT6 scope, lineality-safe dual proof, 66-vs-160 pair clarification, Eno detector-threshold sensitivity, M3D response-construction audit, and overlapping-annotation influence checks. Build details and hashes are in `V37_LATEST_VALIDATION_LOG.txt`.

Key adjudications: the overlap/order Spearman test uses 160 genotype pairs, not the separate 66-pair order-rule subset; Eno's off-event D2 block shifts into the event set at the pre-existing 1e-5 support threshold, but event labels are non-nested; the M3D max-over-four endpoint reproduces exactly and mean/median absolute alternatives retain positive association, while signed terminal response is negative. TRN/iModulon leave-one-group-out checks are descriptive, not cluster-robust inference.

Fresh checks: structural verification passed; the prior 20 targeted checks and 16 incremental adjudication assertions pass; build-input check resolved eight files. The independent 16-triangle witness check passed. The raw-BiGG GLPK cross-check matches selected outputs within 1e-6, but stage-3 active-bound masks differ; no global numerical-solver equivalence claim is made.

**Not complete:** the v37-specific 372-check suite, overlap-aware dependence intervals, flux-/subsystem-matched analyses, regulon join/output provenance, complete exact claim-to-artifact crosswalk, and frozen release gate. No final release is claimed.
