# Reproduce the direct endpoint selector certificate (v47 addendum)

## Claim
For the pinned iML1515 `zwf--gnd` pair at `epsilon = 1/8`, the exact forward-minus-reverse biomass difference is bounded by

**-457787154037/500000000000000 = -0.000915574308074 < 0**

for every feasible first-stage choice within `1e-5` of its order-specific L1 optimum and every feasible joint-stage endpoint within `1e-5` of its anchor-dependent L1 optimum. This is a static model-specific optimization result; it does not establish physiological kinetics or global trajectory tracking.

## Exact replay
From the repository root, with Python 3 and NumPy installed, run:

```sh
OPENBLAS_NUM_THREADS=1 python3 selector_gap_work/verify_direct_selector_lp.py
```

The exact verifier replays the rational first-stage witness checks, root stoichiometric interval propagation, branch coverage and leaf interval traces. It checks every joint competitor against the exact model, reconstructs the direct endpoint LP constraints from exact rational data, interprets the stored LP multipliers as exact binary rationals, clips inequality multipliers to the nonnegative half-line, and adds exact finite-box residual corrections with upward rounding at `1e-15`.

The certified forward component maximum is `43586928788797/50000000000000`; the reverse signed component maximum is `-436327075042007/500000000000000`. Their exact sum is the displayed bound. Sixteen branch leaves are covered (five forward, eleven reverse). The checked competitor pool contains 34 forward and 30 reverse joint-feasible points.

## Candidate regeneration (optional)
The saved multiplier suggestions are in `selector_gap_work/direct_dual_4.npz` and `direct_dual_7.npz`. To regenerate them, SciPy with HiGHS is also needed:

```sh
OPENBLAS_NUM_THREADS=1 python3 selector_gap_work/build_direct_selector_lp.py 4 7
```

Those numerical LP solutions are only candidates. The exact sign claim is established by the rational verifier, not by solver status or its reported optimum.

The 34/30 joint competitor pool combines the base rational set, `round2_repaired_competitors.json`, the tracked `round3_candidate_*.npz` endpoints, and the exact selected joint witness. The newly reconstructed round3 endpoint vectors are stored in `selector_gap_work/round3_repaired_competitors.json`. To rebuild that round3 file from the tracked candidate NPZs, install NumPy, SciPy and SymPy, then run:

```sh
OPENBLAS_NUM_THREADS=1 python3 selector_gap_work/repair_round3_competitors.py
```

The exact verifier independently checks the resulting rational vectors against the pinned joint-stage bounds and all mass-balance equations. Rebuilding candidates or repaired vectors is not needed for the exact replay when the saved files are present.

## Scope and manuscript
The proof closes the wider `1e-5` first-stage gap left open by v46 for this one pair, depth and model. A v48 replay preserves that first-stage tolerance while widening the conditional joint-stage tolerance to `1e-2`; see [`REPRODUCE_V48.md`](REPRODUCE_V48.md). Earlier certificates are preserved. No global tracking or biological-validation claim follows. The LaTeX source addendum is `direct_endpoint_sign_v47.tex`, included by `companion_categorical_v46.tex`. A TeX engine was unavailable in the work environment, so the updated PDF has not been built.
