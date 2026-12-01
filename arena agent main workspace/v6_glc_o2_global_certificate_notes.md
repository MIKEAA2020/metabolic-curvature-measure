# Global selector certificate on a restricted 2D uptake domain

## Finding

A finite endpoint primal--dual cover does support a **global claim on an explicit compact two-parameter domain**, though not on the whole uptake bounding rectangle or all model parameters.

Define the L-shaped region

\[
D=([2,5]\times[9.25,22])\;\cup\;([1,2.5]\times[5,22]),
\]
with coordinates `(q_glc,q_O2)` in uptake-capacity units and all other model bounds held to the locked E22 physiology. The rectangles overlap on `[2,2.5]×[9.25,22]`. Each is tiled by eight triangles (a 3-by-3 vertex grid split cellwise along a fixed diagonal), for 16 triangles total and 18 unique LP vertices. The full eight-anchor reference path and all eight previously certified corner triangles lie in this domain.

On every triangle, endpoint convex interpolation certifies primal/dual optimality through all three sequential stages, using the actual hybrid lexicographic pin formulas. Stage 3's active constraint matrix has full column rank throughout each triangle after fixing variables with positive interpolated bound prices. The independent checker reconstructs each LP bound, all KKT and cross-complementarity conditions, the exact tiling, and reference-path coverage. Overlapping rectangles select the same unique LP optimizer, so the cells glue to a continuous finite piecewise-affine selector on all of `D`, to the recorded numerical tolerances.

The reconstructed Jacobians agree across all 16 triangles to maximum pairwise L1 difference `1.96e-11`. All 18 stage-3 vertex fluxes lie within `5.61e-12` (max component error) of one common affine map anchored at `(5,22)`. Because the certified map on each triangle is affine, this vertex bound extends by convex interpolation to its interior. Thus the single-affine selected-flux claim also holds over `D` to solver tolerance.

## Numerical results

- All 16 triangles pass all 3 stages; independent LP-bound reconstruction error is exactly `0`.
- Independent worst residuals: primal bound `0`; primal rows `3.85e-13`; stationarity `1.72e-11`; dual objective gap `7.70e-10`; cross-complementarity `4.55e-10`.
- Stage-3 rank passes on every triangle; minimum sparse-Gram LU pivot `1.43445e-5`.
- Certified stage-1 growth vertex range `0.0864786–0.4846534` (absolute tolerance branch) and stage-2 pFBA range `80.2317–355.2498` (relative branch); split uptake bounds remain on fixed affine branches throughout each rectangle.
- Exact segment subdivision verifies the entire eight-anchor reference path lies within `D`; the corner triangles at all four designed bends also lie inside `D`.

## What this does not establish

It is **not** global over the full bounding rectangle `[1,5]×[5,22]`, over other exchange bounds, or over all environments/parameters. An exploratory 5×5 grid probe at `(q_glc,q_O2)=(5,5)` differs from the common affine map by `14.26` in maximum flux component (L1 residual `183.67`), so the one-affine-map claim cannot simply be extended to the full bounding box. This point probe is not itself a certificate of the alternate region; a larger multi-cell cover of the full rectangle might be possible, but has not been built.

These are floating-point LP certificates with explicit HiGHS tolerances, not exact-arithmetic rational certificates. The domain-specific global statement is suitable only when clearly scoped to `D` and the fixed model/selector/protocol.

## Artifacts and rerun

- Generator: `/home/user/certify_v6_glc_o2_lshaped_region.py`
- Generator report: `/home/user/v6_glc_o2_lshaped_global_certificate.json`
- Endpoint primal/dual witnesses: `/home/user/v6_glc_o2_lshaped_global_witnesses.npz`
- Independent checker: `/home/user/verify_v6_glc_o2_lshaped_global_certificate.py`
- Independent report: `/home/user/v6_glc_o2_lshaped_global_independent_check.json`
- Exploratory full-box grid (not a certificate): `/home/user/v6_glc_o2_rectangle_grid_probe.json` and `.npz`

```bash
python /home/user/certify_v6_glc_o2_lshaped_region.py
python /home/user/verify_v6_glc_o2_lshaped_global_certificate.py
```
