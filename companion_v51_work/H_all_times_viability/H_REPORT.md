# H — all-times viability for the global selector class (v51 pass 1)

## Result

`all_times_viability_bridge.tex` proves a **conditional all-times
viability theorem** for the pinned v49 selector class:

- If every admissible reference path has biomass at least
  `cut + eta` at all times, then for every `K` with
  `J(K)(q U_hat_omega + S_omega + delta_2) < eta` for both orders,
  the unique constrained tracking trajectories satisfy
  `bio(z_omega(t)) > cut` for all `t >= 0`.
- With the v49 displacement bounds (`U_hat_F < 3.492319`,
  `U_hat_R < 3.494346`, `S_F = 3.523569`, `S_R = 1.155097`,
  `delta_2 <= 0.01`), the explicit sufficient condition is
  **`eta >= 0.41` and `K >= 6`**. At `K = 6` the exact error bounds
  are
  - forward: `6066436723/15000000000 < 0.40443`,
  - reverse: `1020034391/7500000000 < 0.13601`.
- The proof uses the stage-by-stage convolution recursion: stage 1
  error `<= J d0`, stage 2 error `<= J(q d0 + d1)`, and decay during
  the two zero-displacement release stages. The biomass coordinate is
  1-Lipschitz, so the reference margin minus the tracking error is a
  pathwise lower bound.

## Numerical reference-margin screen

`screen_biomass_relaxation.py` builds a valid LP relaxation of the
pinned selector class (first-stage leaf boxes plus the necessary
joint near-optimality budget) and minimizes `y_bio` over it. Results
(`reference_biomass_relaxation.json`):

| order | lowest y_bio lower bound over leaves |
|---|---|
| 0 | 0.8692479492633824 |
| 1 | 0.8506725147263685 |

Together with the exact WT margin (0.4384986067) and the first-stage
leaf lower bound (margin 0.4340253533), this supports a uniform
reference margin of at least **0.4121739** over the cut, hence the
hypothesis `eta >= 0.41` of the theorem.

## What remains exact

- The first-stage leaf traces are used by the direct certificate but
  retain their exact-replay caveat.
- The v48 direct LP records an exact order-1 lower bound
  `y_bio >= 0.87239972215403`; no order-0 lower bound is recorded.
- The relaxation lower bound `y_bio >= 0.8506725` is numerical, not an
  exact certificate. Certifying a uniform `eta >= 0.41` exactly for
  both orders (e.g. by exact rational duals for the two minimization
  LPs) is the remaining step to an unconditional all-times theorem for
  the full pinned class.

## Artifacts

- `all_times_viability_bridge.tex` (compiles standalone, 2 pages)
- `screen_biomass_relaxation.py`
- `reference_biomass_relaxation.json`
- `screen_reference_biomass.py` (the full direct-LP attempt; too slow
  in this environment and superseded by the relaxation screen)
