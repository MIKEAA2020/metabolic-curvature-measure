# H/I/J numerical and recovery-protocol follow-up

**Date:** 1 December 2026. This supplements `ARTIFACT_VERIFICATION_FOLLOWUP.md`; no manuscript was changed. Source and archived outputs are pinned at commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa`.

## 1. Same-horizon time-step experiment

To test sensitivity of the recorded baseline to numerical resolution, `numerical_protocol_checks.py` loads the deposited source definitions and changes only the in-memory `dt = 0.05` literal. It runs the same explicit Euler update, same initial state, same parameters and same coordinatewise `[0,100]` clipping, varying the number of steps to keep physical time fixed at **25** (the original 500 × 0.05). It is not an independent implementation of the differential equations or an adaptive-solver comparison.

| Network | dt | PYR at time 25 | AcCoA at time 25 | ASP at time 25 | largest last-step coordinate change | coordinates at upper cap |
|---|---:|---:|---:|---:|---:|---:|
| H | 0.05 | 0 | 13.3200 | 100 | 100 | 3 |
| H | 0.01 | 100 | 0 | 0 | 41.9461 | 37 |
| H | 0.005 | 100 | 0 | 0 | 15.9780 | 33 |
| H | 0.0025 | 100 | 0 | 0 | 5.9910 | 29 |
| H | 0.00125 | 100 | 0 | 0 | 2.3295 | 24 |
| I | 0.05 | 0 | 13.3200 | 100 | 100 | 3 |
| I | 0.01 | 100 | 0 | 0 | 41.9461 | 41 |
| I | 0.005 | 97.7090 | 0.5328 | 15.9780 | 15.9780 | 1 |
| I | 0.0025 | 100 | 0.1598 | 5.9910 | 5.9910 | 2 |
| I | 0.00125 | 100 | 0 | 0 | 2.3295 | 26 |
| J | 0.05 | 100 | 0 | 0 | 70.3602 | 45 |
| J | 0.01 | 95.1433 | 1.5984 | 41.9461 | 41.9461 | 2 |
| J | 0.005 | 100 | 0.5328 | 15.9780 | 15.9780 | 2 |
| J | 0.0025 | 100 | 0.1598 | 5.9910 | 5.9910 | 2 |
| J | 0.00125 | 100 | 0.0444 | 2.3295 | 2.3295 | 2 |

Differences extend beyond the three displayed coordinates. Comparing each dt to the finest tested dt in maximum norm over *all* coordinates, the differences at dt = 0.0025 are H 84.7216, I 94.8039 and J 43.5126. Therefore this finite refinement sequence **does not demonstrate endpoint convergence**, even with clipping retained; the finest tested run is a comparison reference, not a ground truth. The original baseline itself is strongly time-step-sensitive. Last-step changes alone cannot be compared as derivative residuals across dt; the endpoint comparisons at fixed time are the pertinent refinement test.

Clipping is a substantive part of the simulated update, not merely an output formatting choice. The number reported is the number exactly at 100 at the endpoint, not a count of clipping events. These findings do not identify which mechanism causes the sensitivity, establish a physical oscillation, or prove the underlying unclipped ODE is ill-posed. No knockout or Phase III verdict has yet been recomputed at finer steps, so we cannot infer its corrected pass/fail classification from this table.

## 2. Recovery resets, exhaustive phase-I midpoints

For each archived H/I/J knockout, the source was rerun through the same midpoint (250 original steps), and the initialized recovery state was obtained from the original `simulate_network_recover` with `T=0`. The comparison covers all 44 + 46 + 50 = 140 midpoint states:

| Network | Food reset in | Food coordinates changed per state | ATP changed by food reset | TF reset |
|---|---:|---:|---:|---:|
| H | 44/44 | 4–9 | 5/44 | 0/44 |
| I | 46/46 | 4–8 | 7/46 | 0/46 |
| J | 50/50 | 4–9 | 45/50 | 0/50 |

ATP is classified as a food species in all three networks. Food is first lifted to 10 if below 10; therefore ATP was sometimes lifted to 10 by that operation. The source also has a separate subsequent rule that lifts ATP to 2 if it is below 1, but that rule cannot activate in these H/I/J runs because the previous food reset has already made ATP at least 10. TF's independent conditional top-up did **not** trigger at any of the 140 phase-I recovery starts; it remains part of the general recovery code and might matter in other protocols. Food resets are a real protocol intervention, not merely a code possibility. Whether they change a particular verdict remains to be established with controlled counterfactual reruns.

The complete component-level reset list and time-step output are in `numerical_protocol_checks_output.txt`; reproduce with `OPENBLAS_NUM_THREADS=1 python3 numerical_protocol_checks.py` from this directory.

## 3. Consequence and next dependency

The recorded rows are reproducible as discrete simulation outputs, but the present refinement check fails to establish a stable baseline and the recovery is not a pure continuation of the knockout state. It is therefore premature to assign a corrected biological or mathematical verdict.

Next, establish what mathematical system clipping is intended to approximate (unconstrained ODE, box-constrained/projected dynamics, or another model), because these are not interchangeable. Then implement an independent right-hand side with an appropriate stable integrator and explicit boundary convention, verify solver agreement and residuals, and find a viable steady state if one exists. Only then specify paired knockout/control and restoration arms and perform sensitivity analyses. A physical model may instead need redesigned rates or bounds if those prerequisites cannot be met. This is an investigation plan, not a conclusion that a valid steady state does or does not exist.
