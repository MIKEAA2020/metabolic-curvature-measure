# C — concrete kinetic realizations (v51 pass 1)

## What was built

`synthetic_dynamic_closure_bridge.tex` and
`verify_synthetic_closure.py` construct a fully specified synthetic
mass-action maintenance network:

- precursor `P` (nonessential), essential components `A,B,C`;
- conversions `P -> A` enabled by `C`, `P -> B` enabled by `A`,
  `P -> C` enabled by `B`, with rates `PC`, `PA`, `PB`;
- unit degradation of `A,B,C`, and food input `3` to `P` only;
- exact steady state `x* = (1,1,1,1)`, `v* = (1,1,1)`;
- exact dynamic-realization identities `v(x*) = v*` and
  `N v* - D x* + u_food = 0`;
- essential threshold `theta = 1/2` satisfied;
- productive strongly connected maintenance cycle `C -> A -> B -> C`;
- exact Jacobian characteristic polynomial `(lambda^2+3lambda+3)^2`,
  eigenvalues `-3/2 +/- i sqrt(3)/2` (multiplicity two), so the
  steady state is locally asymptotically stable.

The strengthened verifier was executed successfully: exact rate,
balance, threshold, Jacobian and characteristic-polynomial assertions
passed, and `verified_synthetic_closure.json` records the result. The
bridge is intended to compile standalone (2 pages); no fresh TeX build
was performed.

## Biological status

This is **synthetic**, not biological. It supplies the exact template
for the dynamic-realization checks and shows that a stable positive
maintenance steady state is compatible with them. It does not identify
any molecule or measured kinetic constant. A concrete biological
realization still requires the declared biological kinetic law and
parameters, verification of the same identities and thresholds for
that network, and independent experimental validation. No biological
parameters were fabricated.

## Remaining C work

Substitute a declared biological kinetic model (rate laws,
`k_cat`/`K_m`/enzyme concentrations, food/input law, thresholds) and
verify `v(x*) = v*`, `N v* - D x* + u_food = 0`, essential positivity,
and the declared knockout/restoration protocol. This is externally
dependent.
