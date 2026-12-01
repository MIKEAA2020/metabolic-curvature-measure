# Lexicographic selector: code-to-mathematics tolerance audit

**Status:** formula-level mapping is checked against the persistent repathed engine; numerical rerun with explicit SciPy defaults reproduces the deposited locked score. This is not a global all-parameter uniqueness or continuity certificate.

## Exact sequential optimization encoded by the engine

At parameter `theta`, let the base flux bounds be affine `ell(theta), u(theta)`, and use the split `v=f-r`, `f,r>=0`.

1. **Growth value:**
   `mu*(theta) = max c_bio^T v` subject to `S v=0`, `ell(theta)<=v<=u(theta)`.
2. **Parsimony value:** minimize `sum_r(f_r+r_r)` with the original flux bounds and the biomass lower bound
   `v_bio >= max(ell_bio(theta), mu*(theta) - delta_mu*max(1,abs(mu*(theta))))`.
   The engine sets `delta_mu=1e-9`.
3. **Tie-break:** minimize `w^T v` with the same bounds and biomass pin, and the additional row
   `sum_r(f_r+r_r) <= s2*(theta) + delta_s*max(1,abs(s2*(theta)))`, with `delta_s=1e-9` and seeded fixed `w`.

For the split variables, the implementation uses `f<=max(u,0)` and `r<=max(-ell,0)`. These are piecewise-affine caps; a finite common refinement at the sign-change hyperplanes makes them affine. The `max(1,abs(z))` tolerance factor is piecewise affine on `z<-1`, `-1<=z<=1`, and `z>1`; refining on the corresponding value-function level sets makes each later-stage LP have affine RHS and bounds. This is the concrete link to the finite-piecewise-affine selector proposition.

On the eight certified V6 corner triangles, `mu` stays in `[0.1030,0.3281]`, so `max(1,abs(mu))=1`; `s2` stays in `[91.69,247.11]`, so `max(1,abs(s2))=s2`. Thus both tolerance expressions are affine throughout those patches, not merely at their vertices.

## Numerical solver tolerances (distinct from model tolerances)

The deposited `LPEngine` uses SciPy `linprog(method="highs")` without explicit feasibility-tolerance keys, hence SciPy's default primal and dual feasibility tolerances, each `1e-7`. The persistent reanalysis copy now sets those same values explicitly. It also retains the source presolve behavior (`presolve=True`, retry with `presolve=False` on a failed solve). These internal feasibility tolerances are distinct from the `1e-9` sequential optimization bands above.

Pinned rerun stack: `numpy==2.3.5`, `scipy==1.17.1`, `cobra==0.30.0`, `highspy==1.16.0`. An explicit-tolerance 8x rerun reproduces deposited `kappa_mu` and `kappa_v_lex` for all 433 genes within `9.1e-11`; at `(q_glc,q_O2)=(2,9)`, the selected flux vector agrees exactly with the earlier implicit-default rerun. SciPy `linprog` uses its bundled HiGHS; the convex patch certificate independently calls pinned `highspy` with the same explicit feasibility tolerances.

## Remaining scope boundary

The local convex certificates prove affine stage values and unique stage-3 selected maps only on the eight specified reference-path corner triangles, to their recorded floating-point residuals. The all-parameter final-face uniqueness and boundary-matching assumptions in the ambient theorem remain conditional; local certificates must not be extrapolated to the whole parameter domain.

## Files

- `revision_reproducibility/scripts/lp_engine.py` (explicit solver defaults)
- `revision_reproducibility/requirements-solver.txt`
- `e24_solver_reproduction_explicit_tolerances.log`
- `v6_convex_patch_certificate_wide.json`
- `v6_convex_patch_certificate_independent_check.json`
- `v6_patch_edge_uniqueness_check.json`
