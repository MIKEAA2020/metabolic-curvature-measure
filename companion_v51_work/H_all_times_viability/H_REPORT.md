# H — all-times viability for the global selector class (v51)

## Result

`all_times_viability_bridge.tex` proves a **conditional all-times
viability theorem** for the pinned v49 selector class. The exact
reference-biomass certificate now verifies the theorem's uniform
reference-margin hypothesis for the declared class, conditional on
accepted v49 displacement bounds and the separately verified exact leaf
coverage.

- If every admissible reference path has biomass at least
  `cut + eta` at all times, then for every `K` satisfying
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

## Exact reference-biomass certificate

`screen_biomass_relaxation.py` solves 16 LP relaxations, using each
exact first-stage leaf box and a joint near-optimality budget. The
screen's primal values are useful diagnostics, but the rigorous bounds
come from `certify_reference_biomass_lower_bounds.py`: it exactly
reconstructs the rational LPs, interprets solver marginals as exact
binary rationals, enforces dual signs and applies exact finite-box
residual corrections. All 16 certificates passed.

| order | leaves | minimum exact certified `y_bio` lower bound |
|---|---:|---:|
| 0 / forward | 5 | `0.868981812058213...` (leaf 0) |
| 1 / reverse | 11 | `0.872288344681108...` (leaf 8) |

The overall minimum is the exact rational
`35747042544468823030619147272198942851986257450996770959 / 41136698200622559371861636746838016000000000000000000000`
(`0.868981812058213...`), greater than
`cut + 0.41 = 1697/2000 = 0.8485`. For the other reference endpoints,
the exact first-stage leaf boxes give
`x_bio >= 21813099/25000000 = 0.87252396`; the rational `x0` anchor is
also checked. Thus the minimum over `x0`, all admissible first-stage
endpoints, and all admissible joint-stage endpoints gives the exact
uniform reference margin

`eta_ref >= 17708600383495830746057819558710472835986257450996770959 / 41136698200622559371861636746838016000000000000000000000`

`= 0.430481812058213... > 0.41` over the conservative cut
`877/2000 = 0.43850`. The checker also verifies this cut is at least the
archived half-WT cut
`7899288647189331/18014398509481984 = 0.4384986067...`. Biomass is
linear along each smoothstep interpolation and constant on the release
stages, so endpoint bounds imply the required pathwise reference bound.

The exact checker confirms the recorded v49 per-order leaf `smax`
values are strictly below the outer budgets `S_F = 3.523569` and
`S_R = 1.155097`. Exact branch coverage is a separate v41 verifier
result: branch coverage, six pruned-branch infeasibility certificates,
and all 16 leaf boxes passed. The JSON certificate records exact
rational lower bounds, approximate dual gaps, budgets and SHA-256 hashes
of the input artifacts.

## Scope and artifacts

- This is a biomass-coordinate certificate for the declared pinned
  selector class. It is conditional on accepting the v49 displacement
  bounds and exact leaf-coverage result, as well as the theorem's
  constrained-tracking assumptions. It is not a biological-kinetics
  proof or empirical validation.
- `all_times_viability_bridge.tex` — conditional tracking theorem and
  updated exact-margin status.
- `screen_biomass_relaxation.py` — HiGHS outer-relaxation screen.
- `reference_biomass_relaxation.json` — refreshed primal diagnostics
  for all 16 leaves (not itself a certificate).
- `certify_reference_biomass_lower_bounds.py` — exact rational
  weak-duality checker.
- `reference_biomass_exact_certificates_v51.json` — refreshed exact
  per-leaf and uniform-endpoint certificate.
- `screen_reference_biomass.py` — older direct-LP attempt; too slow in
  this environment and superseded by the relaxation plus exact-dual
  checker.
