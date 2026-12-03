# Projected-model diagnostics through t=100

**Date:** 1 December 2026. Continuation of `STIFF_PROJECTED_SOLVER_FOLLOWUP.md`. This is an exploratory numerical study, not a manuscript revision, biological validation, or certified solution of the projected model.

## 1. Method and qualification

The independent stoichiometric implementation solves the penalty ODE

```
y′=f(P_C y)−(y−P_C y)/ε,     C=[0,100]^d,
```

then reports `x=P_C y`. The previous note proved convergence to the projected dynamics as ε→0, under the stated Lipschitz assumptions. Here BDF is run with ε=0.001 and 0.0001; Radau is independently run at ε=0.0001, all through time 100 at relative tolerance 10⁻⁷ and absolute tolerance 10⁻⁹. All integrations report success. The maximum differences below are empirical comparisons, not certified error bounds. Sampling and comparison at selected times does not establish uniform numerical accuracy between them.

For `x=P_C y`, define the **pointwise projected-field residual** as `||Π_{T_C(x)}f(x)||∞`. This vanishes exactly at a projected equilibrium, but the tangent projection can be discontinuous when the active set changes. At a penalty endpoint x, particularly a coordinate close to but not exactly on a face, its value is a diagnostic, not a certified residual bound for the true projected solution. The script uses a 10⁻¹⁰ boundary-identification tolerance. The force proxy `(y−x)/ε` is not an exact continuous normal flux at finite ε.

## 2. Results under the original cap B=100

| Network | t | projected-field residual | ||f(x)||∞ | penalty-force proxy ||(y−x)/ε||∞ | coordinates at cap | nonfood coordinates below 0.1 |
|---|---:|---:|---:|---:|---:|---:|
| H | 25 | 2.2002 | 249.7073 | 249.7065 | 5 | 7 |
| H | 100 | 0.2918 | 513.5604 | 513.5600 | 10 | 7 |
| I | 25 | 1.9311 | 280.9517 | 280.9508 | 5 | 7 |
| I | 100 | 0.1410 | 500.5660 | 500.5660 | 8 | 7 |
| J | 25 | 3.5820 | 1,819.9606 | 1,819.9564 | 28 | 6 |
| J | 100 | 0.02098 | 1,866.6963 | 1,866.6963 | 28 | 9 |

Values come from ε=.0001 BDF. At t=100 the largest force proxies are GLU, PYR and OAA in all three networks. The fact that `||f(x)||∞` remains large while the projected residual is much smaller illustrates how strongly the constraint acts at the upper faces in these finite-ε calculations. Even the lowest reported residual is nonzero: none of these endpoints is established to be a projected equilibrium. Units depend on the deposited model and should not be read as measured biochemical rates.

Across all three networks and sampled times t=5,10,25,50,100, the maximum endpoint difference between the two BDF ε values is below 9.81×10⁻⁶ in any coordinate; between BDF and Radau at ε=.0001 it is below 1.29×10⁻⁵. This is substantially more encouraging than the tested explicit-Euler refinement at t=25, but no independently resolved Euler trajectory at t=25 is available yet. Small observed solver/ε differences do not guarantee that a stiff solver has captured every switching event or that the true limit error is below those differences.

Seven, seven and nine nonfood coordinates below the nominal 0.1 threshold at t=100 mean these sampled states do not satisfy an all-nonfood-above-0.1 criterion. The intended viability set must be specified before that diagnostic can be elevated into a theorem or a definitive viability verdict.

## 3. Cap sensitivity experiment

For a preliminary model-sensitivity check, I repeated ε=.0001 BDF with caps 50, 100 and 200, same initial state and parameters, through t=100. This changes the mathematical constraint and is not a calibrated biological comparison. All nine runs report solver success, but cap 50 and 200 have not received an independent solver or ε refinement.

| Network | Cap | AcCoA at t=100 | ASP at t=100 | nonfood coordinates below 0.1 | coordinates at upper cap | projected-field residual |
|---|---:|---:|---:|---:|---:|---:|
| H | 50 | 0.02759 | 0.05099 | 7 | 24 | 0.04321 |
| H | 100 | 0.05537 | 0.03567 | 7 | 10 | 0.29180 |
| H | 200 | 0.06906 | 0.03631 | 7 | 4 | 0.10193 |
| I | 50 | 0.02941 | 0.05143 | 7 | 26 | 0.05391 |
| I | 100 | 0.07134 | 0.03951 | 7 | 8 | 0.14100 |
| I | 200 | 0.07346 | 0.03964 | 7 | 4 | 0.08857 |
| J | 50 | 0.01483 | 0.03400 | 5 | 34 | 1.67934 |
| J | 100 | 0.01307 | 0.04610 | 9 | 28 | 0.02098 |
| J | 200 | 0.00873 | 0.04777 | 9 | 27 | 0.06852 |

GLU and PYR are at the respective upper cap in all nine t=100 endpoints. These finite-time results demonstrate dependence of concentrations, active-set counts and some threshold counts on the cap. Because the runs need not be equilibria, they do not establish equilibrium or asymptotic cap dependence. Changing B also changes the bound M used in the earlier convergence theorem.

## 4. Consequence

The constrained-model route is now mathematically specified and has a cross-solver, cross-ε calculation extending beyond the archived baseline horizon. The present results **do not provide a verified viable equilibrium** for matched interventions. They suggest that upper-bound corrections and the choice of cap are central to the model, not innocuous implementation details. A useful next step is to use a continuous complementarity residual, solve the constrained equilibrium equations with an explicit active-set certificate, and check stability and sensitivity; independently verify the candidate and viability definition before running knockout tests.

## Artifacts

- `long_projected_diagnostic.py`, `long_projected_diagnostic_output.txt`, `long_projected_states.json`.
- `cap_sensitivity_check.py`, `cap_sensitivity_check_output.txt`.
- Run with `OPENBLAS_NUM_THREADS=1 python3 <script>` from this directory. Original network source and manuscript were not modified.
