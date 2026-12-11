# Companion v51 — Pass 2 report

## H — all-times viability (conditional theorem proved)

`companion_v51_work/H_all_times_viability/`

- New bridge `all_times_viability_bridge.tex` proves all-times
  viability for any subclass of the pinned v49 selector class whose
  reference paths have a uniform biomass margin `eta` over the cut.
- Explicit sufficient condition: **`K >= 9`** using the
  conservation-law readout bound `c_b <= 0.7051` and the certified
  reference margin `eta_ref > 0.43048181205`; without that sharpening,
  **`eta >= 0.41` and `K >= 13`** suffice from the global speed bound
  `E(t) <= 3D/(2K)` with `D_F < 3.533569`, `D_R < 3.494346`.
  A 400-cell interval-arithmetic certificate further bounds the
  scalar envelope at `K = 9` by `0.5752849867537252`, giving readout
  error `0.4056334431600516 < eta_ref` without changing the threshold.
- **Correction:** the earlier draft used the endpoint value `J(K)` as
  a within-stage bound and claimed `K >= 6`. That inference is invalid
  because the smoothstep velocity vanishes at the endpoint
  (`j_6(1/2) ≈ 0.205508 > j_6(1) ≈ 0.111662`). The v49 final-time
  `K >= 5` result is unaffected.
- An exact rational weak-duality certificate now verifies the
  reference-margin hypothesis for the pinned class: all 16 leaf lower
  bounds exceed `cut + 0.41`, and the uniform reference margin is
  `0.430481812058213... > 0.41` over the conservative cut
  `877/2000 = 0.43850`, conditional on the exact leaf cover and the
  accepted v49 displacement bounds.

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
| H | All-times theorem corrected with global speed bound; exact margin certificate and kernel-projection sharpening (K>=9) added |
| B | Blocked on A interfaces/comparison |
| F | Blocked on C/E/B and external experiments |
