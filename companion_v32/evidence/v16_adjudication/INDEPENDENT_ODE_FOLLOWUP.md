# H/I/J: independent continuous-rate calculation

**Date:** 1 December 2026. This is a diagnostic supplement to `NUMERICAL_PROTOCOL_FOLLOWUP.md`, not a revised benchmark. Source network definitions are from repository commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa`. The manuscript was not modified.

## Question and method

What happens if the deposited reaction rates, dilution and food-supply law are treated as a continuous ODE, **without the source's coordinatewise [0,100] clipping**? The original source does not explicitly say that this unconstrained system, rather than its clipped numerical update, is the intended model. We therefore treat it as a conditional interpretation, not as a replacement for the historical calculation.

`independent_ode_check.py` builds a separate stoichiometric matrix and rate vector from the deposited network data. Its implementation uses the same kinetic constants, substrate saturation, catalyst dependence, dilution, food supply and default initial state. It checks the initial derivative against a very small, unclipped one-step execution of the original code: maximum coordinate discrepancy is below 9×10⁻⁹ in each network. This single-state check is useful but not a proof that the entire independent implementation agrees everywhere.

The script solves to the archived physical horizon t=25 using SciPy's implicit BDF at two tolerances and Radau at a third; it compares final states across solvers. The source Euler/clipping procedure is not used during these integrations. A separate event integration `first_cap_crossing.py` detects the first time any coordinate reaches 100.

## Results: unclipped ODE only

| Network | First coordinate reaches 100 | Maximum coordinate at t=25 | Coordinates above 100 at t=25 | PYR at t=25 | AcCoA at t=25 | ∞-norm of ODE RHS at t=25 |
|---|---|---:|---:|---:|---:|---:|
| H | GLU, t≈3.10481 | 2,334.7606 | 5 | 1,620.5575 | 0.09118 | 138.3908 |
| I | GLU, t≈3.16930 | 2,562.1452 | 5 | 1,874.5271 | 0.09751 | 158.3621 |
| J | GLU, t≈3.51283 | 10,676.0429 | 20 | 10,676.0429 | 0.01655 | 1,117.6241 |

Values shown are the tight BDF results (relative tolerance 10⁻⁸, absolute 10⁻¹⁰). At t=25, tight BDF versus Radau (relative tolerance 10⁻⁷, absolute 10⁻⁹) differs in maximum absolute coordinate by approximately 5.83×10⁻⁶, 6.49×10⁻⁶, and 2.33×10⁻⁵ for H, I and J respectively. Looser BDF differs from tight BDF by at most 0.000237, 0.000265 and 0.001183. All three integrations reported success and their final coordinates were positive. These are empirical cross-solver checks at the stated tolerances, not certified error bounds or a proof of nonnegativity at every time.

These ODE endpoints differ fundamentally from the deposited clipped Euler baseline, which cannot exceed 100. All three ODE solutions cross that boundary long before t=25. The t=25 derivatives are also large, so these endpoints are **not ODE steady states**. This does not rule out a steady state at some other time or initial condition, or a steady state of a different, explicitly constrained model.

## Interpretation and required decision

The source's fixed-step rule is

`x[n+1] = clip_[0,100](x[n] + dt * f(x[n]))`.

Three objects must not be conflated:

1. **The historical discrete map**, whose dt=0.05 outputs were exactly reproduced.
2. **The unconstrained continuous ODE** `x′=f(x)`, whose finite-horizon adaptive solutions are reported above.
3. **A box-constrained continuous model**, for example a projected vector field or differential inclusion: if intended, its boundary dynamics, mathematical solution concept, and numerical convergence need to be specified and checked. The finite-step clipped map is not automatically equivalent to this model at the deposited dt.

The earlier finite-step experiment found no convergence across the tested refinements for the clipped update. The ODE integration shows that simply dropping the clipping changes the state space and yields different finite-horizon behavior; it does **not** resolve what the clipped update converges to. The lower-bound kinetic extension used by the independent code sets a reaction rate to zero when a substrate or its required catalyst is nonpositive; solver stages may evaluate outside the nonnegative orthant. This is consistent with the source's rate guards but numerical convergence at boundaries still requires care.

Before selecting a biologically meaningful benchmark, the model authors must choose and justify the physical meaning of the cap and external food/control interventions. If a cap-constrained model is intended, explicitly define its boundary rule and evaluate convergence of an appropriate method. If the unconstrained rate ODE is intended, determine whether its large concentrations are physically acceptable and test longer-term behavior and possible steady states, including parameter and dimensional-unit justification. In either case, matched controls and a viable reference state are prerequisites for the causal-closure claims. **No corrected verdict is claimed.**

## Reproduction

From this directory:

```
OPENBLAS_NUM_THREADS=1 python3 independent_ode_check.py
OPENBLAS_NUM_THREADS=1 python3 first_cap_crossing.py
```

Saved outputs: `independent_ode_check_output.txt`, `first_cap_crossing_output.txt`. The code is an independent *numerical implementation of the deposited equations*, not validation of the reaction network, parameter values, biology, or Phase III results.
