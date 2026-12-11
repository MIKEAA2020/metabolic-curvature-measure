# Companion v51 — Pass 3 report

## C — kinetic realization (synthetic template complete)

`companion_v51_work/C_kinetic_realization/`

- Built an exact synthetic mass-action maintenance network with
  precursor `P`, essential `A,B,C`, and a productive strongly
  connected maintenance cycle `C -> A -> B -> C`.
- Exact steady state `x* = (1,1,1,1)`, flux `v* = (1,1,1)`, food
  input `3` to the precursor only.
- Verified `v(x*) = v*`, `N v* - D x* + u_food = 0`, essential
  threshold `1/2`, and local asymptotic stability
  (`charpoly = (lambda^2+3lambda+3)^2`).
- The bridge compiles and the verifier writes
  `verified_synthetic_closure.json`.
- **Biological status:** synthetic template only. Concrete biological
  realization remains externally dependent on a declared kinetic law
  and measured parameters; none were fabricated.

## B — noncartesian feedback comparison and semantic fixed point

Still blocked on A. Required next data:

- typed residual objects and backward decoders for all seven arcs,
  including the WCIG candidate;
- compatibility proofs `A_i = M_{i+1}`;
- a noncartesian symmetric monoidal setting and comparison with the
  predictive--Zeno model;
- a composite whose fixed point can be stated and proved or refuted.

The WCIG forward update is a candidate component only; it does not
supply these data or a fixed-point theorem.

## F — independent biological validation

Still externally blocked. No biological experiments or measured
kinetic datasets are available in the repository; no validation was
simulated.

## Updated status

| Item | Status |
|---|---|
| D | Exact stored-history handoff audit done; exact reconstruction remains |
| E | Genome-wide numerical uniqueness done (1,517/1,517); exact certification remains |
| G | Pathwise integration proved; Set-functor obstruction/criterion proved; genuine lift open |
| A | WCIG forward update constructed; interfaces/decoders open |
| C | Synthetic dynamic-closure template proved; biological realization external |
| H | All-times theorem corrected after audit; exact margin certificate and kernel-projection bound (K>=9) added |
| B | Blocked on A interfaces and comparison |
| F | Blocked on C/E/B and independent experiments |
