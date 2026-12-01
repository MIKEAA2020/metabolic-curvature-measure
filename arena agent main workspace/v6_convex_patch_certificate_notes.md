# V6 local convex-patch certificate: scope and verification logic

## Claim certified (numerically, locally)

At the four reference-path corners where flux second-difference mass is resolved (`k=2,4,5,6`, physical coordinates `(3.4,15)`, `(2.0,9)`, `(1.5,7)`, `(1.2,5.5)`), each incoming and outgoing side has a triangular patch in the two uptake parameters `(q_glc,q_O2)`. Each patch is the convex hull of its anchor and two radius-0.05 rays rotated by `±20°` from the corresponding path ray. The actual one-sided path ray lies in the interior of the wedge, through radius `0.05 cos(20°) ≈ 0.04698`.

On all eight triangles, the three successive LPs defining the locked selector have an affine optimal-value function and affine optimal solution (within the measured HiGHS tolerances). The third-stage optimizer is numerically unique throughout each triangle by the active-constraint rank test described below. Thus the one-sided selected-flux Jacobians used in the symmetric path/map split are certified on neighborhoods containing the reference-path tangents—not inferred only from a few finite-difference rays.

## Why the sequential constraints are affine on these patches

1. **Stage 1:** only the glucose and oxygen uptake lower bounds change: `lb_v = -q`; in the LP's `v=f-r` split, the reverse-part upper bounds are `ub_r=q`. These are affine in `q`.
2. **Stage 2:** the biomass lower pin is `mu*(q) - 1e-9*max(1,|mu*(q)|)`. The vertex and convex-patch certificate keeps `mu` in `[0.1030,0.3281]`, so the `max` factor is exactly 1 and this pin is affine in the stage-1 optimal value.
3. **Stage 3:** the pFBA pin is `s2(q) + 1e-9*max(1,|s2(q)|)`. The certified vertex range is `[91.69,247.11]`, so the factor is `s2` and the pin is affine in the stage-2 optimal value. The stage-2 biomass lower pin is affine for the same reason as above.

Stage-1 primal/dual witnesses first certify `mu*(q)` on the triangle. Stage-2 witnesses then certify `s2(q)` under that affine pin, and stage-3 witnesses certify the final tie-break LP under both affine pins.

## Convex primal-dual interpolation argument

For each stage and each triangle, the script stores the primal and dual solutions at all three vertices. The LP coefficient matrix and objective are fixed, while the relevant bound vectors/RHS are affine in the two parameters (recursively, using the already-certified upstream value functions). A convex combination of vertex primal solutions is therefore feasible at the corresponding convex-combination parameter. Likewise, convex combinations of row and lower/upper-bound dual multipliers remain dual feasible. The checker verifies:

- primal column-bound and row-bound feasibility at each vertex;
- stationarity and lower/upper dual signs;
- primal-dual objective equality at each vertex;
- all cross-vertex complementary-slackness products. This last check makes complementarity hold for every convex combination, not just at the three vertices.

Consequently, the interpolated primal and dual objectives agree over the full triangle, certifying an affine optimum/value there up to floating-point residuals. Maximum recorded residuals over the wide patches: row feasibility `7.7e-13`, stationarity `7.6e-11`, objective gap `1.6e-9`, and cross-complementarity `9.3e-10`.

## Stage-3 uniqueness check

For an interior point, any second optimal solution must satisfy all equalities and every bound/inequality carrying a positive multiplier in the interpolated dual. The checker fixes those positively priced bound variables, restricts the equality plus active-inequality matrix to the remaining free variables, and verifies full column rank on each patch. Structural rank is full in all eight cases, and sparse LU of the Gram matrix succeeds; the smallest reported pivot is `1.39e-5`. The path segment inside each wedge is interior. Vertex solves are also directly checked; direct barycenter solves differ from the interpolated flux by at most `1.6e-12`.

## Derived split and scope

The certified vertex maps give `||K_glc||_1 ≈ 68.75450547`, `||K_O2||_1 ≤ 1.11e-10`, and `||K_+ - K_-||_1 ≤ 3.30e-10`. The symmetric split assigns reaction L1 mass `288.76892298` to path-tangent changes and `7.95e-9` to map-Jacobian changes. The actual peak statistic (maximum over stencil, reaction, and gene) is reproduced by the path component for all 433 genes within `4.57e-10`; the largest map-only gene peak is `4.58e-10`.

This is a floating-point primal-dual certificate on eight finite, local triangles. It does **not** certify the rest of the reference path, all directions around each corner, other paths, or exact rational arithmetic. It does overcome the absence of one common simplex basis in stages 1/2: the certificates interpolate primal/dual witnesses, so basis signatures may vary while the optimal values and final selected map remain affine on each certified triangle.

## Reproduction artifacts

- `certify_v6_convex_patch_wide.py`
- `verify_saved_v6_convex_patch_certificate.py` (independent post-hoc matrix/KKT/cross-complementarity/rank check)
- `v6_convex_patch_certificate_independent_check.json`
- `v6_convex_patch_certificate_wide.json`
- `v6_convex_patch_vertex_primal_dual_data_wide.npz`
- `derive_v6_convex_patch_wide_split.py`
- `v6_convex_patch_wide_map_path_split.json`
- `v6_convex_patch_wide_jacobians.csv`
- `v6_convex_patch_wide_event_split.csv`
- `v6_convex_patch_wide_gene_peak_split.csv`
