# iJO1366 projected environmental fan: numerical/tolerance result

- **Status:** `NUMERICAL_TOLERANCE_OUTER_VERTEX_ATTAINMENT_PASS_FOR_SOLVER_PINNED_FACE`
- **Date:** 2026-12-07
- **Projection:** `(PGI, G6PDH2r)` over `q_glc ∈ [1,5]`, `q_O2 ∈ [5,22]`
- **Important:** this is not an exact-rational certificate of the true primary-biomass-optimal face and not the full 2,583-reaction-coordinate fan.

## Result

The first projected milestone now has a **cellwise numerical/tolerance outer-vertex attainment pass** for the affine primary face pinned by solver-reported primal objective planes. The result is materially stronger than the earlier 12-direction/pointwise-only audit: a finite outer polygon is constructed from dual support bounds, its environmental pair-regions are enumerated exactly, and primal support witnesses are checked at every pair-region vertex so convex interpolation covers each pair-region interior and its closed boundary.

| Check | Result |
|---|---:|
| Primary-value envelope | 5 cells / 10 triangles; exact-Fraction areas sum to 68 |
| Adaptively selected support directions | 24 |
| Closed common environmental support cells | 187; exact area cover passes on all 10 triangles |
| Nonempty outer-vertex pair-regions | 2,101 |
| Pair-region vertices with primal support witnesses checked | 8,323 |
| Distinct support LP cache entries used by the attainment pass | 4,645 |
| Failed pair-region witness checks | 0 |
| Maximum projected outer-vertex / primal-witness mismatch | `2.4581e-8` (declared limit `1e-6`) |
| Maximum reported primal equality/bound residual | `1.6999e-10` (declared limit `2e-7`) |
| Maximum combined-direction LP primal/dual gap | `5.1261e-8` |
| Pair-region geometry replay | 51,612 pair tests; 2,101 positive-area regions; zero nonempty line/point-only regions; zero polygon mismatches; all 8,323 witness flags/counts verified |
| Supplementary pointwise outer-polygon check | 571 centroid/partition-vertex probes; maximum outer-vertex distance to pointwise hull `2.1131e-8` |

The separate verifier implements its own exact-Fraction convex clipping, area, and support-pair enumeration, then matches every serialized region in the attainment artifact. It checks the linkage, count, and pass flag for each of the 8,323 recorded vertex witnesses; it does not rerun those LP solves. Every bounded 24-halfplane outer polygon vertex is represented by a nonparallel support-plane pair. On the pair's exact environmental validity region, the outer vertex is affine in the environmental coordinates; the checked primal witnesses at that region's vertices interpolate to a tolerance-level feasible witness throughout the region. The dual support planes bound the projected set from outside. This establishes the outer/attainment comparison cellwise for the **solver-pinned affine face**, rather than relying on a finite environment grid.

## Adaptive direction-refinement trail

The center-versus-boundary normal discrepancy led to two finite adaptive rounds. Four integer-ray hypotheses were added in round one; after probing all 131 resulting cell centroids, 64 had at least one polygon edge normal more than `1e-3` from the 16 directions then considered. Eight additional hypotheses were added in round two. These are numerical hypotheses, not exact normal-ray proofs.

| Stage | Directions | Refined environmental cells | Successful centroid probes | Centroid probes with an edge normal > `1e-3` from current directions | Boundary vertex probes |
|---|---:|---:|---:|---:|---:|
| Round 1 | 16 | 131 | 131 | 64 | — |
| Round 2 | 24 | 187 | 187 | 0 | — |
| Round-2 partition boundary audit | 24 | 187 | — | — | 384/384 passed; 0 flagged |

Both refinement overlays passed exact area coverage on all 10 primary triangles; the boundary audit probed all 384 unique partition vertices. These centroid and boundary results are finite pointwise diagnostics only; they are not the interior-coverage argument. That argument is the all-cell pair-region outer-vertex attainment pass above, whose scope is explicitly limited to solver tolerances.

## Reproducible artifacts

All paths below are relative to `arena agent main workspace/audit_package/optimal_set_fan/`:

- `IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json` — original 12-direction baseline; explicitly incomplete by itself.
- `IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND1_2026-12-07.json` — first four added integer-ray hypotheses and 131-cell refinement.
- `IJO1366_PGI_G6PDH2R_ADAPTIVE_REFINEMENT_ROUND2_2026-12-07.json` — eight more rays; 187-cell, 24-direction common refinement and centroid probes.
- `IJO1366_PGI_G6PDH2R_REFINED_BOUNDARY_PROBES_2026-12-07.json` — pointwise hull probes at all 384 unique vertices of the 24-direction partition.
- `IJO1366_PGI_G6PDH2R_OUTER_POLYGON_SAMPLE_CHECK_2026-12-07.json` — exact 24-halfplane outer-polygon construction compared with pointwise hulls at 571 sampled points.
- `IJO1366_PGI_G6PDH2R_OUTER_VERTEX_ATTAINMENT_2026-12-07.json` — cellwise pair-region primal witness checks and exact region geometry.
- `IJO1366_PGI_G6PDH2R_OUTER_VERTEX_REGION_ENUMERATION_CHECK_2026-12-07.json` — replay check for pair-region enumeration and linked witnesses.
- `PROJECTED_FAN_CERTIFICATION_PLAN_2026-12-07.md` — the original frozen one-environment plan, annotated with the later environmental result and its scope.
- Reproduction scripts: `certify_ijo1366_projected_environmental_fan.py`, `audit_ijo1366_candidate_cell_interiors.py`, `audit_ijo1366_candidate_normal_changes.py`, `refine_ijo1366_candidate_directions_round1.py`, `refine_ijo1366_candidate_directions_round2.py`, `audit_ijo1366_refined_cell_boundaries.py`, `check_ijo1366_candidate_outer_polygons.py`, `certify_ijo1366_outer_vertex_attainment.py`, and `verify_ijo1366_outer_vertex_region_enumeration.py`.

The support upper planes and environmental/outer-polygon geometry are calculated with exact `Fraction` arithmetic over the stored binary-float LP data and support directions. Reproduction of the new pointwise LP checks used Python 3.11.2, COBRApy 0.32.1, NumPy 2.4.6, and SciPy 1.17.1.

## Scope and limitations

1. **Primary face is solver-pinned, not exactly certified.** On the primary envelope, the maximum reported primal/dual gap is `1.2758e-7`. The affine face planes are interpolated from floating-point primal objective values. The exact-rational primary-optimal set is **not** certified.
2. **Primal witnesses are numerical.** Their equality and bound residuals are below the declared limits, but no exact-rational flux witnesses or rigorous Hoffman correction are supplied. The JSON stores projected witnesses and residual summaries, not all 2,583 flux values.
3. **The 24 support rays were selected adaptively.** Their exhaustive role for the solver-pinned projected polytope comes from the outer-vertex attainment argument and its residual checks; the integer-ray hypotheses themselves were inferred from numerical edge normals.
4. **The result is only a 2D projection.** It does not enumerate the full normal fan in all 2,583 reaction-flux coordinates.

Accordingly, describe this as a **numerical/tolerance completion of the first projected environmental-fan milestone for the solver-pinned affine primary face**. Do not describe it as an exact-rational certificate of the true primary-optimal set. The exact-primary-face proof and the full reaction-space fan remain open.
