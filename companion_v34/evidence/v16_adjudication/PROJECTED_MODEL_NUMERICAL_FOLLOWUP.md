# Projected-model follow-up: refinement and boundary corrections

**Date:** 1 December 2026. This continues `PROJECTED_DYNAMICS_BRIDGE.md` and `NUMERICAL_PROTOCOL_FOLLOWUP.md`. It uses the pinned H/I/J code at commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa` and does not modify the manuscript or the deposited source.

## 1. Refining the clipped scheme

I instrumented the deposited Euler update in memory, without changing its reaction laws or parameter values. I ran its unperturbed default initial condition to fixed physical time 25 with `h=0.00125`, `0.000625`, and `0.0003125`. This is a test of finer projected-Euler **discrete maps**, not an independent solution of the projected differential inclusion.

| Network | Maximum coordinate endpoint difference: h=0.00125 vs 0.0003125 | Maximum difference: h=0.000625 vs 0.0003125 | Upper projection correction at h=0.0003125 | Lower projection correction at h=0.0003125 |
|---|---:|---:|---:|---:|
| H | 97.3617 | 80.9072 | 7,748.36 | 432.83 |
| I | 87.4900 | 81.9398 | 8,338.20 | 347.18 |
| J | 98.6241 | 98.6578 | 148,683.49 | 29,271.60 |

For each step and species, the **upper correction** is `max(raw−100,0)` and the **lower correction** is `max(−raw,0)`, where `raw=x+h f(x)` is the tentative Euler value. The totals in the table sum these signed-direction magnitudes over species and steps for the entire interval. They are accumulated numerical projection adjustments, in concentration units summed across different species—not net mass, a biological flux measurement, or a certified continuous-time normal integral. Large repeated corrections can accumulate even though every individual state remains in `[0,100]`.

At the finest tested step, the top upper corrections are GLU 3,352.51, PYR 2,014.48 and ALA 1,336.83 for H; GLU 3,610.74, PYR 2,369.87 and ALA 1,382.88 for I; GLU 50,266.90, PYR 41,077.90 and OAA 22,716.88 for J. The printed run output records counts of coordinate-step projection events and further details. These values are sensitive to h; in particular they **cannot yet be taken as converged boundary fluxes**.

The endpoints have not converged over this tested refinement range. This does not contradict the fixed-time convergence theorem in the bridge note: the theorem makes a limit statement and does not specify that these h values are small enough. It does mean neither the finest run nor its correction totals should be treated as the projected-system solution.

## 2. A structural distinction: lower versus upper projection

For the deposited rate laws, the **unclipped ODE is quasipositive on the nonnegative box**: at `x_i=0`, any reaction consuming coordinate i has zero rate because its substrate saturation factor is zero; remaining reaction contributions are nonnegative, dilution is zero, and food supply is nonnegative. Hence `f_i(x)≥0` on each lower face. Under the standard uniqueness hypotheses, the nonnegative orthant is forward invariant for the ODE (on any interval of existence).

There is also a conservative, directly computable explicit-Euler positivity bound. For coordinate i, let

```
K_i = δ + 1_{i is food} (food_supply_rate/2)
      + Σ_{r consuming i} |S_ir| k_r A_r / K_m,
```

where `A_r=1` for a constitutive reaction and `A_r=B` for a catalyzed reaction, `B=100`. Here `k_r` includes any source override for nonconstitutive reactions; the constitutive branch in the source does not apply overrides. All other substrate saturation factors are at most 1 on the box, and each catalyst is at most B. Therefore, on the box,

```
f_i(x) ≥ −K_i x_i.
```

Consequently the tentative Euler coordinate `x_i+h f_i(x)` is nonnegative whenever `h K_i≤1`. If `h≤1/max_i K_i`, **no lower clipping can occur at any step**, regardless of the trajectory, so long as the upper projection keeps the state within the box. This is only a sufficient bound, not a necessary stability threshold, a convergence certificate, or a bound on upper clipping.

`positivity_bound.py` computes these conservative bounds directly from the pinned reaction lists:

| Network | max Kᵢ | Coordinate attaining max | Sufficient h for no lower clipping |
|---|---:|---|---:|
| H | 100,000.05 | ALA | ≤ 9.999995×10⁻⁶ |
| I | 101,000.05 | ALA | ≤ 9.900985×10⁻⁶ |
| J | 101,000.05 | ALA | ≤ 9.900985×10⁻⁶ |

These values are much smaller than the finest tested `0.0003125`; a conservative bound below a step size does not itself prove that lower clipping must occur. Here the instrumentation separately confirms that it did occur. Lower-face clipping at those steps is a numerical overshoot correction, rather than something required to keep the exact quasipositive ODE from instantaneously crossing zero. By contrast, the **upper** boundary is reached by the independently integrated unclipped ODE, so a cap is a substantive modeling constraint, not just a positivity guard. This does not by itself quantify the limiting upper normal force.

## 3. Implications and next step

The projected-limit theorem is mathematically sound and applies, but the route is not yet an experimentally usable bridge at the tested resolution. In particular:

- We have not numerically solved the projected inclusion independently, established a projected steady state, or estimated convergence error at h=0.05.
- The unusually restrictive conservative positivity bound identifies stiffness/overshoot as a plausible numerical issue; it is not by itself a condition number, a proof of the cause of endpoint sensitivity, or a practical prescribed step size.
- The mathematical cap and its reaction-independent correction must be justified before interpreting a boundary-supported state as biological self-maintenance.

The next useful investigation is a stiff, boundary-aware solver or complementarity formulation for the projected system, validated against sufficiently resolved fixed-step trajectories on a shorter horizon first. Track normal corrections by species and test a stationary complementarity residual; do not infer a fixed point from a single endpoint. Only after numerical convergence and a viable reference are established should one rerun matched causal controls. In parallel, an analytical bound exploiting actual kinetics rather than worst-case 100-valued catalysts may greatly improve the crude global h estimate.

## Reproducibility

Run `OPENBLAS_NUM_THREADS=1 python3 projected_refinement_check.py` and `python3 positivity_bound.py` from this directory. Results are saved in `projected_refinement_check_output.txt`, `projected_refinement_states.json`, and `positivity_bound_output.txt`. The refined runs change only dt, the memory retention of trajectories, and diagnostics in an in-memory copy of the original code.
