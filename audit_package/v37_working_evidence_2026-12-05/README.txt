V37 four-audit working evidence — December 2026

This is an audit-only evidence bundle, separate from `audit_package/v37_release`. It gathers the reruns, scripts, result tables, witness archives, adjudications, and working plan generated during the four-audit evidence review. It is not a manuscript release or a freeze.

Contents are grouped by their existing V37 filenames and include: P0 metric/LP reruns; M1 semantic, GPR-aware counterfactual, and marker reruns; P1/P2 reproduction and exploratory sensitivity tests; MOMA reproducibility/optimal-face diagnostics; the reference-path and 2D witness audits; independent raw-JSON/SciPy and raw-JSON/GLPK validations; the GLPK all-stage KKT, cross-vertex complementary-slackness, exact modular active-matrix rank follow-ups, and all-row raw-JSON GLPK-versus-HiGHS MOMA backend diagnostic; relevant audit adjudications; and the current joint implementation plan.

The 2D LP evidence is limited to the stated two-rectangle L-shaped domain. Numerical solver checks are not exact-rational proofs. The GLPK and HiGHS reduced-cost masks differ, but both certificate constructions pass their own KKT/cross-vertex checks and full-rank uniqueness tests. Do not promote exploratory association tests to confirmatory claims based solely on this bundle.

Reproduction inputs (model and pinned source tables) are identified by the run reports and remain available from the repository's cited source commits; they are not duplicated here. Intermediate stdout logs, caches, temporary extraction files, manuscript/PDF builds, release checksum manifests, and freeze files are intentionally excluded.

This bundle has a separate `SHA256SUMS.txt`; it does not update or replace any release checksum/freeze. No manuscript, PDF, release checksum, freeze, or main-branch file is included for modification.
