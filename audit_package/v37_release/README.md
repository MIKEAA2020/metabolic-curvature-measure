# v37 audit working package (not a final release)

This directory preserves the v37 manuscript deliverables and the audit artifacts created during the December 2026 revision. A copy is pushed on branch `audit/v37-working-package-2026-12-02` at `audit_package/v37_release/`. The PDF corresponds to the included TeX source (46 pages). Source assets and their hashes are included in `V37_BUILD_INPUTS_SHA256.txt`; multiplicity-analysis inputs and their pinned source provenance are documented in `MULTIPLICITY_INPUTS_README.md` and `MULTIPLICITY_INPUTS_SHA256.txt`.

A joint adjudication of three independent v37 audits, including disputed-point resolutions and a gated implementation plan, is in `V37_THREE_AUDIT_ADJUDICATION_AND_PLAN.md`.

The residual-corrected value--flux result and independent V6 stage-1-versus-selected-biomass audit are included in `V37_VALUE_SELECTED_BIOMASS_AUDIT.txt`, with rerunnable code in `audit_v37_value_selected_biomass.py` and the five pinned inputs in `value_audit_inputs/`. The pointwise biomass gap is the declared `1e-9` tolerance; the residual is constant to numerical precision on the certified 16-triangle domain.

The revised manuscript now proves continuity of the ideal exact fixed-matrix lexicographic selector by a Hoffman-bound induction, including the stated piecewise-affine tolerance bands. The parameter-dependent-objective discontinuity example is explicitly outside those hypotheses. The proof does not establish global equivalence of the finite-tolerance solver output; that remains conditional on local numerical certificates. Reproduction patch and build record: `implement_v37_fixed_matrix_continuity_patch.py` and `V37_STEP1B_BUILD_LOG.txt`.

The signed angle-defect result now invokes Cheeger–Müller–Schrader's curvature-measure convergence theorem for uniformly fat Euclidean secant approximations, with interior-test/boundary scope stated. The unsupported 13-probe numerical illustration has been removed. Reproduction patch, proof fragments, and build record are in `implement_v37_signed_seclaw_patch.py`, `V37_SECLAW_*.texfrag`, and `V37_STEP1C_BUILD_LOG.txt`.

The reconstruction result is now deliberately narrower: raw strong-L1 convergence is asserted only for the proved uniform right-triangle lattice, exact facet assignment, and compact interior subsets. The localized total-variation inequality compares each union of cells with its assignment preimage. Other meshes require verified quadratic consistency or a corrected dual-diamond construction. Reproduction script and log: `implement_v37_reconstruction_scope_patch.py` and `V37_STEPD_BUILD_LOG.txt`.

## Verification boundary

- Structural, build-input, and 20 targeted checks passed; see `V37_PASS_LOG.txt` and `V37_TARGETED_AUDIT_LOG.txt`.
- This is **not** a completed 372-check v37 suite.
- `V37_NUMBER_CROSSWALK.csv` and the numeric line index are incomplete/section-routed aids, not exact verification of every numeric claim.
- Post-hoc BH families and rounded/bound-only p-value limitations are disclosed in the manuscript and implementation notes.
- This working package does not claim publication, peer review, or final release status.

## Included

Manuscript TeX/PDF, source/build scripts, required figure/reference assets, multiplicity source inputs and hashes, crosswalk/index, and audit notes/logs. Build intermediates and unrelated historical datasets are intentionally excluded.
