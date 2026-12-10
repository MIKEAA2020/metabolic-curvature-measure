# Companion v51 — Pass 2 report

## H — all-times viability (conditional theorem proved)

`companion_v51_work/H_all_times_viability/`

- New bridge `all_times_viability_bridge.tex` proves all-times
  viability for any subclass of the pinned v49 selector class whose
  reference paths have a uniform biomass margin `eta` over the cut.
- Explicit sufficient condition: **`eta >= 0.41` and `K >= 6`**.
  Exact error bounds at `K = 6`:
  - forward `< 0.40443`,
  - reverse `< 0.13601`.
- Numerical LP relaxation over both orders gives
  `y_bio >= 0.8506725...`, hence a uniform reference margin of at
  least `0.4121739...` over the cut, supporting the hypothesis for
  the full pinned class.
- The theorem is conditional because the lower bound is numerical and
  the first-stage leaf traces retain their exact-replay caveat. The
  v48 direct LP records an exact order-1 lower bound but no order-0
  lower bound. Exact certification of `eta >= 0.41` for both orders is
  the remaining step to an unconditional all-times result.

## C — concrete biological kinetic realizations

Still externally blocked. The repository's kinetic realization is an
engineered controlled-exchange network, not a biological kinetic
model. Required external inputs are a declared kinetic law and
parameters, food/input law, thresholds, dynamic-realization
identities, and a knockout/restoration protocol. No biological
parameters were fabricated.

## B — noncartesian feedback comparison and semantic fixed point

Depends on A. The WCIG forward update is now a concrete candidate
component, but the typed residual object, backward decoder, six other
interfaces, noncartesian comparison, and fixed-point identification
remain open.

## F — independent biological validation

Depends on C and, for broad claims, E/B. No independent biological
experiments were performed or simulated.

## Current status of the eight items

| Item | Status after passes 1–2 |
|---|---|
| D | Pass 1 exact audit complete; exact reconstruction remains |
| E | Pass 1 numerical genome-wide screen complete; exact certification remains |
| G | Pathwise integration proved; Set-functor obstruction/criterion proved; genuine lift open |
| A | WCIG forward update constructed; backward decoder + seven typed interfaces open |
| C | Scoped; externally blocked on biological kinetic data |
| H | Conditional all-times theorem proved; exact reference-margin certification remains |
| B | Blocked on A interfaces/comparison |
| F | Blocked on C/E/B and external experiments |
