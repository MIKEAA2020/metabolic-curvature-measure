# v27 connection-focused revision

## What changed

v27 is a new source/PDF; v26 remains untouched. The Discussion limitation that said the E24 predictor was “not yet decomposed” has been corrected. The revised text now says precisely that the locked reference-path score has a map/path-tangent decomposition on the certified domain, while making no claim of invariance across arbitrary paths/selectors or of causal transcriptional interpretation. The tie-break remark was updated accordingly.

Three supported internal connections are made explicit:

1. The map/path event identity organizes two distinct empirical regimes: straight iML1515 sweeps (constant tangent; detected response at active-set boundaries), versus the V6 reference path in `D` (common affine selected-flux Jacobian; path-tangent changes account for resolved peaks). The negative control is included as the zero/zero case. The text explicitly warns that these are different model/protocol demonstrations, not a pooled comparison.
2. The certified common Jacobian predicts the four biomass-value slope kinks at path corners. The seven predicted segment slopes match observed slopes within `3.27e-14`; predicted corner jumps match within `5.80e-14`. The text keeps this event-level value projection separate from any gene-level objective attribution.
3. On this particular reference path, the event-summed curvature score is `3.0000×` the peak score for all 424 nonzero genes, within `1.29e-11` in the ratio. This is explained by the negligible oxygen Jacobian column and the four nonzero glucose tangent changes with relative magnitudes `(1/2,1,1,1/2)`. It is explicitly not generalized to other paths. The manuscript also distinguishes this second-difference event sum from first-difference flux-movement controls.

Detailed numerical records:
- `/home/user/v6_affine_value_path_link_v27.json`
- `/home/user/v6_event_TV_peak_link_v27.json`
- `/home/user/v6_glc_o2_connection_audit_v27.json`

Scripts:
- `/home/user/audit_v6_affine_value_path_link_v27.py`
- `/home/user/audit_v6_event_TV_peak_link_v27.py`

## Build and checks

A clean three-pass pdfLaTeX build completed on 2026-12-01 using the `microtype` expansion workaround documented in `BUILD_v26.md`. The PDF is `v27_build/journal_manuscript_v27_connections_draft.pdf` (40 pages). No unresolved references/citations; five overfull hboxes remain, maximum 8.72 pt. The v26 exact geometry, raw-witness, GLPK, and conditional exact-rank audits remain the certificate basis; this revision adds the path/value connection checks above.

The v27 source, PDF, build record, and new connection-audit scripts/reports are hashed in `v27_audit_manifest.sha256` (audit snapshot, not a complete release manifest).

## Scope and remaining limits

The new connections are diagnostics under the locked model, selector, path, and solver tolerances. The L-shaped domain does not expand to the full uptake rectangle or other bounds. The transcript association remains observational/in-sample and no causal regulatory mechanism is inferred. Exact active-matrix ranks remain conditional on numerically identified positive-dual active sets, as documented in the v26 trust manifest.
