# v26 scope-reconciled manuscript build and audit

## Revision rationale

v26 is a new file; v25 is preserved unchanged. The audit found stale, now-understated limitations in v25 after the L-shaped certificate paragraph had been added: the abstract, boundary-matching assumption, Methods description, and technical-proof discussion still said the 2D evidence covered only the eight corner patches (or left all model-specific uniqueness and continuity obligations open). These passages contradicted the new, independently checked 16-triangle domain certificate. v26 reconciles those statements and explicitly limits the claim to the finite L-shaped uptake domain and fixed E22 bounds.

The v26 source now distinguishes exact rank from numerical active-set selection: modular determinants prove full column rank over the rationals for every triangle face, conditional on the positive-dual active sets selected from floating-point endpoint witnesses. Primal/dual feasibility and strict dual-price signs remain residual-checked rather than exact rational LP certificates. The global claim remains limited to the covered domain and stated solver tolerances; the full bounding box and other exchange bounds remain outside scope.

## Independent and exact checks

The v26 LPEngine-based verifier is `/home/user/verify_v6_glc_o2_lshaped_global_certificate_v26.py`; it leaves the earlier v25 verifier/report untouched. To address the shared-engine concern at the root, two further tools now rebuild from the locked raw BiGG JSON without COBRApy/LPEngine:

- `/home/user/raw_model_witness_audit_v26.py` independently rebuilds matrices/bounds and checks all 54 saved endpoint-stage witnesses plus 48 triangle-stage cross-complementarity groups. It is a no-solver numerical KKT/duality checker.
- `/home/user/independent_glpk_lshaped_check_v26.py` independently rebuilds and solves all 54 vertex-stage LPs using GLPK 5.0. It compares stage objective values and the final selected flux, not stage-1/2 flux representatives, which are nonunique.

`/home/user/exact_geometry_audit_v26.py` checks the rectangle tiling and reference path using rational arithmetic. `/home/user/exact_modular_face_rank_certificate_v26.py` proves full column rank for all 112 nonempty faces (16 triangle interiors, 48 edge copies, 48 vertex copies) using exact rational model coefficients and nonzero minors modulo prime 1,000,003; 66 distinct HiGHS-derived active matrices are checked. `/home/user/exact_modular_rank_certificate_v26.py` additionally checks the 16 full-triangle active sets obtained from the separate GLPK duals. The rank proofs are exact **conditional on active sets selected by numerical endpoint dual prices**; dual positivity/KKT validity itself remains a float64 residual claim. HiGHS and GLPK return different positive-bound masks due to dual degeneracy; both solvers' full-triangle active matrices pass exact rank, while the full 112-face exact rank run uses the HiGHS endpoint active sets.

Latest runs pass. Raw-input witness audit worst residuals: bound reconstruction `0`, primal bound `0`, row `3.85e-13`, stationarity `1.72e-11`, dual gap `7.70e-10`, cross-complementarity `4.55e-10`. GLPK-vs-HiGHS maxima: stage-1 growth `6.71e-11`, stage-2 pFBA `5.07e-8`, stage-3 objective `2.21e-8`, final selected flux `5.74e-9` max norm. Exact geometry confirms the 16-triangle tiling and full reference path. All 112 face rank checks and both-solver triangle rank checks pass. Common affine-map agreement remains numerical: maximum Jacobian difference `1.96e-11` L1; maximum common-plane vertex component error `5.61e-12`. Tiered claim statuses and residual trust assumptions are recorded in `/home/user/v6_glc_o2_trust_manifest_v26.json`.

## Build and source checks

A clean three-pass pdfLaTeX build completed on 2026-12-01 using the documented environment workaround:

```bash
cd /home/user/audit_package
for i in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error -file-line-error \
    -output-directory=v26_build \
    '\PassOptionsToPackage{expansion=false}{microtype}\input{journal_manuscript_v26_scope_reconciled_draft.tex}'
done
```

The PDF is `v26_build/journal_manuscript_v26_scope_reconciled_draft.pdf` (39 pages). No undefined references or unresolved citations were reported; five overfull hboxes remain, with maximum 8.72 pt. Source scan found 64 labels, no duplicates or unresolved internal references, and all six included figure files exist. Former stale claims limiting the new 2D certificate to only the corner patches were removed from v26.

## Scope still not established

- No single-affine-map claim over the full `[1,5]×[5,22]` rectangle; the exploratory `(5,5)` probe differs by 14.26 flux units in max norm.
- No claim for other exchange bounds, environments, models, or parameter dimensions.
- Endpoint LP optimality, strict dual-price signs, cross-complementarity, and common-affine-map agreement remain float64 residual checks. Matrix rank is exact over the rationals for the tested active sets, but the active-set selection is numerical; this is not a complete exact rational primal-dual certificate.
- Full submission release audit, public code/data deposit, final figure/table adjudication, and any remaining number-ledger work are not complete. The v26 source, PDF, checker, report, and this build record are hashed in `v26_audit_manifest.sha256` (audit snapshot only, not a complete release manifest).
