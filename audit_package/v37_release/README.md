# v37 audit working package (not a final release)

This directory contains the current staged v37 manuscript and audit artifacts. It is maintained on branch `audit/v37-working-package-2026-12-02`. This is a **working package**, not a publication, tagged release, or claim that all analyses have been independently reproduced.

The included manuscript TeX/PDF are byte-pinned in `PACKAGE_SHA256.txt`. The PDF is 47 pages and was rebuilt after the BT6 scope and lineality-safe dual-proof changes and the n=160 statistical clarification. Build details and current hashes are in `V37_LATEST_VALIDATION_LOG.txt`.

The value-function proof projects out free equality multipliers before using a finite vertex representation. The BT6 ratio is restricted to its reproduced finite setup. The apparent 66-pair rho/p mismatch is resolved: the order-rule test uses 66 pairs; the separate overlap/order test uses 160 and reproduces its reported p-value from pinned source records.

Fresh local checks: structural checks passed, targeted checks passed 20/20, build-input check resolved eight files, and the 16-triangle witness audit passed. A separate raw-BiGG GLPK cross-check agrees on selected outputs within the stated tolerance, but stage-3 active-bound masks differ. Therefore this does **not** establish operational active-set or domain-wide numerical-solver equivalence. See `V37_V6_TRIANGLE_WITNESS_RERUN.txt` and `V37_GLPK_CROSS_BACKEND_RERUN.txt`.

**Not complete:** the v37-specific 372-check suite has not been run; remaining empirical disputes and the exact claim-to-artifact crosswalk remain open. No final release is claimed.
