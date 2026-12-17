# Genome screen, projected fan, and biological-validation status

**Scope date:** 2026-12-07

**Branch:** `arena/c19b87ca-metabolic-curvature-measure` (active)

## Direct answers

- **Historical genome-wide scan: complete.** The final archived JSON covers all 1,517 tasks. The separate 2026-12-07 refresh is **not confirmed complete**: the last recorded checkpoint was 988/1,517 and its output directory is absent in this checkout.
- **Projected fan: complete to solver tolerances for the scoped 2D object.** This is an exact-Fraction enumeration of the finite support outer polygon's normal cones for iJO1366 `(PGI, G6PDH2r)` over `q_glc ∈ [1,5]`, `q_O2 ∈ [5,22]`, with solver-pinned affine biomass planes. It is not an exact-rational proof of the true primary-optimal face or the full 2,583-reaction fan.
- **Extended random-cut study: complete.** 120 common cuts/model × 17 nodes across three models; all 360 model-cut rows passed the `1e-6` residual gate (30,600 LP solves). Estimates and threshold sensitivity are in §3.
- **Exact fan-chord sweep: complete.** 5,000 iJO1366 cuts; 5000-cut event estimates and a 120-cut matched finite-grid crosswalk are in §4.
- **Independent biological validation: not established.** Existing GSE4706 results are post hoc and fail the positive-screen criterion. New model-based cut prevalence must not be called biological prevalence.

## 1. Genome-wide scan

The verification script and machine-readable output are `companion_v51_work/selector_uniqueness/verify_genome_wide_screen_completion_2026-12-07.py` and `companion_v51_work/selector_uniqueness/GENOME_WIDE_SCREEN_COMPLETION_AUDIT_2026-12-07.json`.

- The iML1515 roster contains 1,516 genes; with wild type, **1,517 expected tasks**.
- The consolidated historical JSON has **1,517/1,517** unique task keys, all `status: ok` and `numerically_unique_stage3: true`; no duplicate, missing, or extra tasks. Recorded totals are 1,517 unique, zero nonunique/inconclusive/lex-infeasible/errors; elapsed 1,486.7 seconds.
- The append-only JSONL has the same task keys, but its `b0116` row is stale: the final JSON records successful retries after an earlier HiGHS status-15 failure. Use the consolidated JSON as the finished result.
- The distinct refresh was last recorded at 988/1,517. Its `refresh_20261207/` directory/output is absent here, so its completion remains unknown.

This is numerical/tolerance screening, not exact uniqueness certification.

## 2. Projected normal-fan certificate

Main files under `arena agent main workspace/audit_package/optimal_set_fan/`:

- `IJO1366_PGI_G6PDH2R_COMPLETE_PROJECTED_NORMAL_FAN_2026-12-07.json` — full 2D region/cone enumeration.
- `IJO1366_PGI_G6PDH2R_SOLVER_PINNED_FACE_CELL_FEASIBILITY_2026-12-07.json` — independent face nonemptiness checks.
- `enumerate_ijo1366_projected_normal_fan.py` and `verify_ijo1366_solver_pinned_face_cell_feasibility.py` — replay scripts.
- `IJO1366_PGI_G6PDH2R_FAN_SOURCE_INPUTS_2026-12-07.tar.gz` — compact frozen source bundle for replay.

Results:

- **10** primary triangles, **187** refined environmental cells, and 24 support halfplanes per cell, including signed coordinate axes that bound the outer H-polytope.
- Independent replay: **51,612** pair tests; 1,309 parallel, 48,202 empty, 2,101 positive-area regions; zero nonempty zero-area regions, missing records, or geometry mismatches.
- All **2,101** positive-area vertex-validity regions were checked with exact Fraction intersections/slacks. Each generic cone is a pointed wedge with two active constraints.
- All **8,323** outer-vertex region-corner LP witnesses passed (4,645 unique support-LP cache entries); zero failures. Maximum projected-coordinate mismatch `2.46e-8`; maximum reported primal residual `1.70e-10`.
- The separate zero-direction audit passed **384/384** unique primary-triangle/environment-partition vertices: max equality residual `6.19e-11`, max bound violation `5.55e-11`, pin residual `0`, and zero primal-dual gap `0`.
- Boundary active sets are included in the enumerated output: 8,323 edge occurrences (7,951 with two active constraints, 372 with three) and 8,323 point occurrences (7,579 with two, 744 with three). Counts are per region occurrence, not deduplicated geometric segments/points.

The geometry is exact over stored binary-float support directions and residual-corrected dual planes. LP-derived attainment and nonemptiness remain tolerance-based. The independent pair replay does not rerun LPs. **No exact-rational primary-face or full reaction-space fan certificate is claimed.**

## 3. Extended paired multi-model random-cut study (completed)

`run_multimodel_projected_range_random_cut_extended_2026-12-07.py` extended the pilot to **120 common cuts/model × 17 points/cut** (seed `20261207`). The original 24 cuts are nested and the old 9-node locations are retained. It records biomass optimum plus min/max FVA endpoints for PGI and G6PDH2r; event labels are interior secant-slope jumps relative to each channel's scale. The earlier 24×9 pilot had 6/24 iJO1366 and 13/24 iML1515 value/endpoint cuts at thresholds `1e-5`–`1e-4`; for iAF1260 it had 10/24 value versus 13/24 endpoint cuts at `1e-6` (10/24 each at the larger thresholds). Those smaller finite-grid counts are superseded by this nested higher-resolution analysis.

- **360/360 model-cut rows passed** the declared `1e-6` residual gate; 6,120 sampled model-points and 30,600 LP solves. No failed rows.
- Max equality / bound residuals by model: iJO1366 `1.48e-11 / 3.05e-10`; iML1515 `5.65e-11 / 2.24e-10`; iAF1260 `2.96e-7 / 1.32e-7`. Biomass pin residual was zero in all three summaries.
- Cut counts out of 120 (biomass-value kink / any of four projected FVA endpoint kinks; endpoint-only in parentheses):

| Model | threshold `1e-6` | `1e-5` | `1e-4` |
|---|---:|---:|---:|
| iJO1366 | 20/20 (0) | 20/20 (0) | 20/20 (0) |
| iML1515 | 62/62 (0) | 62/62 (0) | 61/62 (1) |
| iAF1260 | 39/115 (76) | 39/39 (0) | 38/39 (1) |

The `iAF1260` endpoint result is highly threshold-sensitive: at `1e-6`, 115/120 cuts have an endpoint event, versus 39/120 at `1e-5`. No model had value-only cuts at any tested threshold. These are finite-grid, model-specific event frequencies—not biological prevalence.

At threshold `1e-6`, paired cross-model bootstrap risk differences (20,000 resamples; unadjusted exploratory McNemar tests) were:

- iJO1366 minus iML1515: biomass and endpoint outcomes both `-35.0` percentage points (95% bootstrap interval `[-43.3,-26.7]` pp).
- iJO1366 minus iAF1260: biomass `-15.8` pp (`[-22.5,-9.2]`); projected endpoint `-79.2` pp (`[-85.8,-71.7]`).
- iML1515 minus iAF1260: biomass `+19.2` pp (`[+12.5,+26.7]`); projected endpoint `-44.2` pp (`[-53.3,-35.0]`).

The paired contrasts condition on these 120 random cuts and are not population-level comparisons. Full per-row results and summaries are `MULTIMODEL_PROJECTED_RANGE_RANDOM_CUT_EXTENDED_2026-12-07.jsonl` and `.json`.

## 4. Exact projected-fan random chords and finite-grid crosswalk

`analyze_ijo1366_exact_fan_random_chords_2026-12-07.py` swept **5,000** random chords (same endpoint law and seed) across all 2,101 positive-area iJO1366 fan regions using exact `Fraction` clipping. It independently replayed all 405 open-interval midpoints on the first 40 cuts; every replay passed. All chord intervals partitioned exactly, and each open interval had one primary solver triangle. Mean exact region intersections were 58.95/cut. This is exact geometry over the stored, tolerance-attained finite fan—not an exact-rational LP certificate.

- A primary **envelope-cell** change occurred on `706/5,000` cuts: **14.12%** (Wilson 95% CI `13.18–15.11%`).
- A projected **support-pair incidence** change occurred on `3,188/5,000`: **63.76%** (Wilson 95% CI `62.42–65.08%`). The support-pair event tracks changes in the projected polygon's vertex structure; it is distinct from a biomass-value kink or a kink in four scalar FVA endpoints.
- The 120 iJO1366 cuts matched exactly, endpoint-for-endpoint, to the completed 17-node LP study. Exact envelope-cell changes and sampled biomass-value kinks both flagged 20/120 at each threshold (`1e-6`, `1e-5`, `1e-4`), with 120/120 agreement. By contrast, exact support-pair incidence changed on 77/120, while the 17-node coordinate-FVA endpoint rule flagged 20/120: 57 exact-only, zero sampled-only, and 63/120 overall agreement (52.5%, Wilson 95% CI `43.63–61.22%`). This is an estimand/resolution comparison—not evidence that one label is biologically correct and the other wrong.

The full fan sweep and matched-cut audit are `IJO1366_PGI_G6PDH2R_EXACT_FAN_RANDOM_CHORD_PREVALENCE_2026-12-07.json` and `IJO1366_EXACT_FAN_VS_FINITE_GRID_CROSSWALK_2026-12-07.json`. The fan frequencies are conditional on iJO1366, the solver-pinned face, the declared fan tolerance scope, and the uniform-endpoint chord law. They are not biological prevalence and do not generalize to other models or to the full reaction-space projection.

Prior context: the 13 purposive sweeps have 1,934 interior sample nodes, 91 flux-slope-jump sites, 41 coincident with biomass-value kinks, 50 flux-only sites, and zero value-only sites at the existing threshold. The earlier iML1515 screen used 4,000 random cuts and 25,107 sampled active-set-signature labels on a 34×34 grid, but lacked per-event growth-value slopes and projected-range readouts.

## 5. Biological comparison and validation

No new independent biological validation was performed. Existing evidence remains retrospective/descriptive:

- P0 score replay across 433 genes has max error `5.89e-11`; 424 scores are nonzero. On the tested path the score is algebraically tied to glucose sensitivity, and its rank correlation with maximum associated-flux burden is `rho = 0.99998` (median absolute percentile-rank gap 0; 90th percentile 0.00472). It has little leverage to distinguish those predictors. M3D response correlations near 0.43 are descriptive and do not eliminate gene/operon dependence.
- In the post hoc GSE4706 transfer, the 40-hour primary `MSE(controls) - MSE(score-augmented)` was `-0.01260` (MSE 0.19176 vs 0.20436; conditional operon-bootstrap 95% CI `[-0.02963,-0.00101]`), so adding the score worsened the metric. At 500 hours, the secondary difference was `-0.001185` (MSE 0.22128 vs 0.22247; interval `[-0.00436,0.00167]`), with no demonstrated improvement. The evaluator was unblinded/post hoc and had a preliminary three-of-five-fold run before its eligibility amendment; it is not confirmatory.
- PRECISE's 15 matched perturbation/control contrasts across 12 targets and 1,380 iModulon rows remain descriptive, not independent gene-level validation.

**Conclusion:** do not claim reliable validation of a new crease-specific biological prediction yet. The P0 reference path has no resolved selected-flux Jacobian change and GSE4706 is not an untouched matched-condition replication. A credible next biological test requires a frozen, discriminating prediction tested on untouched or prospective matched-uptake data, with independent perturbation/operon-level replication and predeclared evaluation.

## Reproduction

The fan source bundle can be extracted and replayed with the pinned numerical dependencies (`cobra==0.32.1`, `numpy==2.3.5`, `scipy==1.17.1`):

```bash
python -m pip install --target /tmp/fan-deps cobra==0.32.1 numpy==2.3.5 scipy==1.17.1
mkdir -p /tmp/fan-inputs
tar -xzf 'arena agent main workspace/audit_package/optimal_set_fan/IJO1366_PGI_G6PDH2R_FAN_SOURCE_INPUTS_2026-12-07.tar.gz' -C /tmp/fan-inputs
PYTHONPATH=/tmp/fan-deps python -B 'arena agent main workspace/audit_package/optimal_set_fan/enumerate_ijo1366_projected_normal_fan.py' \
  --input-dir /tmp/fan-inputs \
  --feasibility-json 'arena agent main workspace/audit_package/optimal_set_fan/IJO1366_PGI_G6PDH2R_SOLVER_PINNED_FACE_CELL_FEASIBILITY_2026-12-07.json' \
  --output /tmp/fan-replayed.json

# Exact-fan random-chord sweep and independent interval-midpoint replay
PYTHONPATH=/tmp/fan-deps python -B 'arena agent main workspace/audit_package/optimal_set_fan/analyze_ijo1366_exact_fan_random_chords_2026-12-07.py' \
  --cuts 5000 --verify-cuts 40 --output /tmp/exact-fan-chords.json

# Re-run the paired three-model 17-node LP study (writes 360 JSONL rows)
PYTHONPATH=/tmp/fan-deps python -B 'external_audits/4th wave/run_multimodel_projected_range_random_cut_extended_2026-12-07.py' \
  --cuts 120 --points 17 --seed 20261207 \
  --output /tmp/multimodel-random-cut.json --jsonl /tmp/multimodel-random-cut.jsonl

# Matched exact-fan vs finite-grid crosswalk on the nested iJO1366 cuts
PYTHONPATH=/tmp/fan-deps python -B 'external_audits/4th wave/compare_exact_fan_and_finite_grid_cut_labels_2026-12-07.py' \
  --fan-sweep /tmp/exact-fan-chords.json --lp-jsonl /tmp/multimodel-random-cut.jsonl \
  --output /tmp/fan-vs-grid-crosswalk.json
```
