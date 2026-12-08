# v37 audit implementation — pass log and verification boundary

**New working manuscript:** `journal_manuscript_v37_audit_implemented.tex`  
**Base:** `journal_manuscript_v36_adjudicated.tex` (kept unchanged)  
**Generator:** `make_v37.py`  
**Structural QA:** `verify_v37_structure.py`

## Dedicated implementation passes

1. **Mathematical repair/elevation.** Replaced the misleading codimension-two-only wording with the dimension-correct statement for convex piecewise-affine functions on a `p`-dimensional parameter domain: the distributional Hessian is facet-supported; the Alexandrov Monge–Ampère measure has vertex atoms given by `p`-dimensional subdifferential volume; degenerate lower-dimensional gradient hulls yield zero atoms. Generalized the dual-optimal-face identity using `p`-dimensional Lebesgue measure, and rewrote both proofs to match the generalized statements. Kept the numerical checks explicitly identified as planar/two-parameter examples. Corrected the higher-dimensional simplex-volume argument rather than implying the planar shoelace proof alone establishes it.
2. **Results/methods audit carried forward.** Retained the M1 inventory (12 iML1515 runs plus the iJO1366 replication), aceA control attribution, eno event/off-event accounting, explicit M3 `κ`, `ε`, `J_support`, and `J_Δv` definitions, the `n=433` rank set, tie-inclusive top-quartile count, all nine FBA conditions, and distinction between 440 distinct reactions and 1,760 reaction-by-event entries.
3. **Interpretability/provenance.** Added the `435 → 433 → 424` gene flow, a reading hierarchy for the focal M3D correlation and its adjusted companion versus secondary/exploratory analyses, explicit nominal-p-value language outside specified correction families, and a principal figure/table-to-artifact map covering M1, the certificate, M3D, path/tie-break robustness, and stabilization figures. The regulon row explicitly flags its remaining score-join/output crosswalk. This map is not claimed to be the complete release crosswalk.
4. **Ambition without overclaim.** Turned plausible cross-species conservation and metabolite-mediated memory predictions into named, falsifiable conjectures, distinct from established propositions and results. The measured single-species claims remain unchanged; no new causal or equivalence conclusion is introduced.
5. **Release gate.** Corrected the previous blanket reproducibility wording: the v37 source does not claim that the historical 372 checks have been run on one frozen v37 package. Data Availability continues to distinguish the repository working snapshot from a curated/versioned archival release.

## Checks run

- `make_v37.py` runs from the unchanged v36 source and applies 26 exact transformations.
- All three support scripts pass `py_compile`.
- `verify_v37_structure.py`: all 16 structural/content assertions pass; 71 labels are unique, all internal references resolve, all environments are paired, and brace balance is zero.
- Restored the missing local bibliography input `journal_manuscript_v25_dam_refs.tex` from the exact Git blob already present on `main`; its Git blob SHA-1 and SHA-256 were checked. It covers all 28 citation keys used in v37 (29 bibitems; one unused).
- Fixed `\graphicspath` to use `../../download/` for the repository checkout layout (`arena agent main workspace/audit_package/`); this resolves the six shared figures from the existing root-level `download/` tree while the unique conceptual PDF remains local to the workspace package.
- `verify_v37_build_inputs.py`: all seven graphics and the bibliography input resolve locally; SHA-256 values for the manuscript and eight direct build inputs are recorded in `V37_BUILD_INPUTS_SHA256.txt`. All nine source/reference/graphic inputs were byte-verified against their expected repository paths on `main` at commit `b9b60d593a0480bee39fc912916a8a6d90738c08`. This is dependency verification—not a LaTeX build.
- Follow-up repair on the working source: a fresh run exposed that the helper was selecting a commented revision-history mention of `\graphicspath`, so six root-level `download/` graphics were falsely reported missing. The helper now removes unescaped TeX comments before scanning, resolves the active graphic paths, and records manifest names relative to the repository root. Rerun result: eight direct inputs resolved, citation keys covered, and all nine manifest checksums pass. This remains dependency validation only; it is not a LaTeX build. Clarification for the active branch `arena/c19b87ca-metabolic-curvature-measure`: `audit_package/v37_release/` is absent from this tree and is not part of the main/companion-paper working package. That path was found only on the separate remote branch `origin/audit/v37-working-package-2026-12-02`, where it contains a different bundled manuscript source and helper. Its PDF and checks are not evidence for this active source.
- The audit-carried-forward quantitative statements were checked for presence, not re-derived in this pass. No new empirical analyses or simulations were run.

## Still a pre-submission gate

No LaTeX engine (`pdflatex`, `xelatex`, `lualatex`, or `tectonic`) is installed in the workspace, so v37 has **not** been compiled or visually inspected. The complete number-to-artifact crosswalk, full frozen-source/input checksum inventory, run log for all 372 checks on that exact frozen source, independent audit of the expanded general-dimensional proofs, and a version-specific archival release are also outstanding. The figure/table map is navigation, not a substitute for those gates.
