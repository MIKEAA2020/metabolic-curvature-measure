# Same-endpoint V6 path-geometry stress test

## Setup

The same locked iJO1366 lex selector, weights/seed, gene rules, outcome table, 57 points, and finite-difference formula were used for three alternative paths joining `(q_glc,q_O2)=(5,22)` to `(1,5)`:

1. Original eight-anchor polyline sampled at equal arclength in dimensionless uptake coordinates, scaling glucose by its span 4 and oxygen by its span 17.
2. Rounded version of the same polyline with quadratic Bezier corner fillets, trimming 12% of the shorter adjacent segment at each genuine corner, sampled at equal normalized arclength.
3. Direct straight endpoint chord, sampled uniformly.

The original locked equal-per-segment path is included as a baseline. Outcomes are unchanged from the locked analysis. The same 1/56 finite-difference step is used for each 57-point curve.

## Key results

| Path | Genes with score > 1e-6 | Pearson, log score vs response | Partial r given baseline expression | Spearman vs locked score (resolved common genes) | Total reaction second-difference mass |
|---|---:|---:|---:|---:|---:|
| Locked original sampling | 415 | 0.415 | 0.278 | — | 288.77 |
| Original polyline, equal normalized arclength | 415 | 0.415 | 0.278 | 0.99994 | 127.10 |
| Rounded polyline, equal normalized arclength | 415 | 0.415 | 0.278 | 0.99994 | 127.09 |
| Direct endpoint chord | 0 | not reported | not reported | not reported | 3.66e-8 |

For the arclength/rounded variants, median gene score is about 0.60–0.61 times the locked score over common resolved genes. Thus normalized reparameterization materially alters absolute score magnitude but barely changes ranks or the observed response association.

The endpoint chord's maximum gene score is `3.02e-10`; its total second-difference mass is `3.66e-8`. Every gene score is below the `1e-6` practical resolution floor. Its sampled flux path is affine between endpoints to maximum absolute residual `3.04e-12`; growth is affine to `7.58e-15`. The raw tiny positive scores produced apparently nonzero correlations, but those are numerical-floor artifacts and are deliberately excluded from interpretation. The threshold is a conservative diagnostic, well above the measured `5.8e-11` score sensitivity to tighter solver feasibility tolerances, but it is not a formal error bound.

## Numerical map/path projection

A second pass projected each sampled flux onto the common affine Jacobian (the mean of the eight Jacobians reconstructed from the certified corner triangles), then finite-differenced the affine `K(q-q0)` component and its residual. On the original locked path, the path component recovers the gene peaks within `5.9e-11`, while the maximum residual-map gene peak is `4.35e-10`. On the normalized-arclength polyline and rounded alternative, path-only peaks reproduce the observed peaks within `1.9e-10` and `1.4e-10`; maximum residual-map gene peaks are `3.37e-10` and `3.70e-10`. On the chord, the affine-path component has maximum gene peak `3.98e-13`; the residual component accounts for only the unresolved numerical remainder (maximum `3.02e-10`). The maximum sampled flux deviation from this common affine plane is `2.2e-11` across the alternatives.

This is a **numerical projection**, not a primal--dual certification of the alternative paths. For alternatives, the residual can include both map deviation and solver error. It supports the path-tangent interpretation at sampled points but does not prove no active-set changes between those samples.

## Interpretation and limitations

- These runs show strong **path-geometry/parameterization dependence** of the absolute peak score. Same-polyline reparameterization and corner rounding preserve rank, but change magnitude; the straight chord removes the resolved score at the sampled points.
- The chord is only an endpoint/sample numerical check, not a primal-dual certificate. No claim is made that all intermediate points or nearby parameter values are globally in one chamber.
- This is not independent biological validation: the fluxes and scores come from the same metabolic model, selector, and gene map.
- The normalized uptake arclength metric is a declared choice; other biologically justified scalings could give different magnitudes.
- Scores for unresolved genes are excluded only for the alternative-path resolved-score comparisons; locked-paper analyses retain their previously specified panel and aggregation.

## Artifacts / rerun

- Generator: `v6_path_geometry_robustness.py`
- Solver-noise-aware summary: `v6_path_geometry_robustness.json` and `_summary.json`
- Raw unthresholded values: `v6_path_geometry_robustness_raw_unthresholded.json` (do not interpret the chord correlations in this raw file)
- Summary script: `summarize_v6_path_geometry_robustness.py`
- Numerical map/path projection: `decompose_v6_path_geometry_map_path.py` / `v6_path_geometry_map_path_decomposition.json` and `v6_path_geometry_common_affine_jacobian.npz`
- Per-path flux/growth/score NPZ files: `v6_path_geometry_*.npz`
- Console log: `v6_path_geometry_robustness.log`
