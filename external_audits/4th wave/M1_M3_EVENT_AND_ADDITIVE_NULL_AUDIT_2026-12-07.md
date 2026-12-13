# M1 iJO1366 event alignment and M3 additive-null cutoff audit

**Date:** 2026-12-07
**Scope:** Reanalysis of deposited trajectory masks, sampled second differences, and single-knockout flux vectors. No LP re-solves or new double-knockout solves were performed. These diagnostics do not certify solver-basis changes or LP chamber crossings.

## M1: iJO1366 glucose support masks and stencil labels

Inputs are `download/m1_m3/m1_ijo_glucose.npz`, `download/m1_m3/m1_points_ijo_glucose.csv`, and the iJO1366 record in `download/m1_m3/m1_summary.json`. The deposited primary support mask agrees exactly with `abs(V) >= 1e-6`; the robustness mask agrees with `abs(V) >= 1e-5`. The point-level CSV event flags also agree with the centered two-step support/bound-mask comparison.

At `1e-6`, there is **one adjacent-sample support transition**, from sample 114 to 115. It adds 19 reactions and loses none; support cardinality changes from 421 to 440. The centered-stencil rule labels centers 114 and 115, so these two labels represent the one support transition, not two distinct events. The full material bound mask has zero adjacent-sample transitions (cardinality two throughout). Neither labeled stencil passes the separate M1 `1e-5` changed-reaction materiality check; this does not remove the `1e-6` support transition.

The recomputed unscaled sampled `D2` total is `6.480722854284728e-9`; the two labeled stencils contain `0.009954170040594986` of that sum. Recomputed `D2` rows align to the saved CSV with maximum absolute error `4.996739586491417e-21`. At `1e-5`, three support transitions add 1, 1, and 3 reactions at sample pairs 26–27, 75–76, and 87–88, producing six centered-stencil labels; the full bound mask again has zero transitions.

Interpretation is limited to thresholded support/bound masks and row-level finite-difference alignment. The input path is a straight glucose-bound sweep, not a path with corners. The audit does not re-solve the LP, identify the exact basis, or certify that the parameter interval lies in one chamber.

## M3: thresholded additive-vector null

Inputs are `download/m1_m3/m3_singles.npz`, `download/m1_m3/m3_pairs.csv`, and `download/m1_m3/m1_wt_reference.npy`. The selected, stratified/targeted panel has 2,779 pair rows, including 40 synthetic-lethal pairs; it is not exhaustive.

For `Q_t(d) = sum_{r: |d_r| > t} d_r^2`, define `x = v_i - v_0` and `y = v_j - v_0`. At **each** cutoff, the script recomputes all three terms in

`epsilon_null(t) = Q_t(x + y) - Q_t(x) - Q_t(y)`.

The stored `kappa_i` and `kappa_j` are not substituted into this calculation. They are used only in the separate reconstruction check at the deposited engine cutoff `1e-6`. The deposited observed `eps_add` remains the double-knockout scalar at `1e-6`; consequently, `eps_add - epsilon_null(t)` at other cutoffs is a cutoff-sensitivity diagnostic, not a same-cutoff observed residual.

| Cutoff `t` | Spearman `abs(null)` vs. `J_dR` | `abs(null)` vs. `J_support` | `abs(eps_add - null(t))` vs. `J_dR` | Nonzero null rows |
|---:|---:|---:|---:|---:|
| 0 | 0.789170 | 0.741728 | 0.753976 | 2,779 |
| 1e-7 | 0.874709 | 0.822125 | 0.827863 | 2,779 |
| 5e-7 | 0.874709 | 0.822125 | 0.827863 | 2,779 |
| 1e-6 | 0.874709 | 0.822125 | 0.827863 | 2,779 |
| 2e-6 | 0.874720 | 0.822136 | 0.827866 | 2,779 |
| 1e-5 | 0.874720 | 0.822136 | 0.827866 | 1,089 |

At the primary cutoff, the deposited `abs(eps_add)` correlations are `0.865` with `J_dR` and `0.800` with `J_support`; the additive-null correlations are `0.875` and `0.822`, while the absolute scalar-residual correlations are `0.828` and `0.772`. These are descriptive correlations on the selected pair panel, not independent-pair inference. The null is at least as strongly associated with both overlaps as the observed score at the primary cutoff, so the observed association alone does not establish nonadditive rerouting.

The 5,558 pair-row singleton-term reconstruction errors at `1e-6` have median `4.443034561744468e-12` and maximum `1.32685781317754e-6`, using the script's normalization `abs(reconstructed - stored) / max(1, abs(stored))`; repeated genes follow pair-panel multiplicity. The single-KO vectors are deposited as float32. Of 7,556,101 additive-vector coordinates, 6,989,246 lie within `1e-7` of zero, so the cutoff-zero result is especially sensitive to numerical near-zeros.

Double-knockout flux vectors are absent from the deposited files, so `z = v_ij - v_i - v_j + v_0` and `||z||` cannot be reconstructed. The analysis therefore cannot determine whether overlap predicts vector nonadditivity. All results are exploratory and cutoff-sensitive; they are not causal or selector-independent evidence of metabolic rerouting.

## Reproduction and machine-readable reports

Run with Python 3, NumPy, and SciPy available:

```bash
python3 'external_audits/4th wave/verify_ijo_glucose_event_alignment.py'
python3 'external_audits/4th wave/verify_m3_additive_null_cutoff_sweep.py'
```

In the current sandbox, these commands were run with `PYTHONPATH=/tmp/v51deps` because NumPy and SciPy are installed in that environment-local directory. The scripts write:

- `external_audits/4th wave/IJO1366_GLUCOSE_EVENT_ALIGNMENT_2026-12-07.json`
- `external_audits/4th wave/M3_ADDITIVE_NULL_CUTOFF_SWEEP_2026-12-07.json`
