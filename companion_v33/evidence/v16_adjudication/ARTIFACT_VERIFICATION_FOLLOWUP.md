# Independent RAF enumeration and H/I/J benchmark trace

**Purpose:** resolve feasible open questions identified in `JOINT_ADJUDICATION_V16.md`, without editing the manuscript. **Date:** 1 December 2026. Repository source and archived CSVs were retrieved at commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa`. The user-supplied 6,342-line text is byte-identical to the manuscript body in the workspace, as recorded in the adjudication.

## 1. RAF counts and small-network definition: resolved

I independently encoded the 11 reactions printed in the manuscript and the food set `{a,b}`. The checker computes **iterated food closure**, checks that every reactant and at least one catalyst of each selected reaction belong to that closure, and derives cover relations by testing for intermediate RAFs. It does not import the deposited RAF script. It enumerates all 2,047 nonempty subsets and obtains:

| Network | Subsets | Nonempty RAFs | Hasse covers | Unique maximum | Archived node/edge lists |
|---|---:|---:|---:|---|---|
| Five reactions | 31 | 6 | 7 | all five reactions | exact match |
| Eleven reactions | 2,047 | 16 | 21 | all eleven reactions | exact match |

For both enumerations, every pairwise union of enumerated RAFs is also an enumerated RAF. Run `python independent_raf_check.py` from this directory to reproduce the comparison. The count, nodes and edge sets match the deposited CSVs—not just the two headline counts. This independently verifies the finite combinatorial example; it does **not** verify the optic lift, the value of κ, or viability preservation in the continuous dynamical sense.

The five-reaction specification absent from the manuscript is present in [`scripts/inverse_limit_raf_construction.py`](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/c4453495cccb7fc03d3d183e531a92b5fda50eaa/scripts/inverse_limit_raf_construction.py): it is exactly reactions r1–r5 of the 11-reaction construction. Thus the earlier concern was **textual auditability**, not an inability to locate the network.

### New implementation caveat and a branching overclaim

The two deposited enumeration scripts use `food ∪ all products of the chosen reactions` as their test pool rather than iterating food reachability. In a general network that is weaker: for example, with food `{a}` and a single self-catalyzed reaction `x→x` with catalyst `x`, the product-pool test accepts `{r}` although `x` is not food-reachable. The independent checker found **no discrepant subsets on either of the two specific deposited networks**, so the reported finite counts are correct despite this implementation weakness. Replace the general predicate with the iterative closure if the code is to support arbitrary networks; don't infer validity from these special cases.

The manuscript's definition uses **at least one** catalyst per reaction, while its interpretation says r6/r8/r10/r11 each *require* catalysts from two branches. The listed catalyst sets are alternatives, not conjunctions. For a concrete witness, `{r1,r2,r3,r4,r5,r6,r8}` is a valid RAF containing r8 but not r7: its closure contains r8's catalyst `e`, not `i`. This refutes the claim that r8 requires the r7-produced catalyst `i`. It does not show the RAF poset lacks branching; the 21-cover enumeration confirms the opposite. If two-catalyst dependence is intended, define conjunctive catalysis and recompute the model and all counts.

## 2. H/I/J phase-I outputs: reproduced exactly, but protocol differs from the claimed test

I executed the **unchanged functions and model definitions** in the source prefixes of `autopoiesis_network_H.py`, `I.py`, and `J.py`, stopping before their top-level printing/plotting and output writes. `full_phase1_check.py` reruns every 500-step phase-I record and compares it to the archived CSVs. It reproduces **all 44 H, 46 I and 50 J rows**, with maximum absolute error 0 for baseline, knockout-final, knockout-minimum and recovery-final concentrations, and no flag or verdict mismatches. The reproducibility is exact for these phase-I records in this environment; it does not reproduce or validate the Phase III perturbed trajectories.

### Root causes in the source

1. **The recorded “baseline” is not shown to be a steady state.** `baseline = simulate_network(..., T=500)` and `baseline_final = baseline[-1]`. Under this discrete simulator, the maximum coordinate change between the final two steps is 100 for H, 100 for I, and 70.3602 for J. For example, H and I PYR changes from 100 to 0 in that single step. This conclusively means the recorded last iterate is not a fixed point of the *implemented discrete update*. It does not by itself prove what the original continuous ODE would do under a stable, converged integrator.
2. **Knockouts are not initialized from the baseline.** `closure_test` starts each knockout by calling `simulate_network(network, knockout_species=m_j, T=T)` without `init_concs=baseline_final`. That function initializes all non-food species to 0.1 and food to 10. Thus the knockout is from a common default initial condition, not from the computed pre-knockout state in Definition `def:autopoiesis`. The exact phase-I output reproductions confirm this is the behavior that produced the deposited rows.
3. **The success flag does not compare with the unperturbed trajectory.** `knock_success = knock_final[m_j] < 0.1`—it contains no requirement that the baseline was above threshold, that a decrease was caused by knockout, or that a matched unperturbed control has a different final value. This explains why H/I PYR and J G6P/AcCoA/ASP have baseline 0 and still receive `knockout_success=True`; it does not establish that the knockout caused a drop from a viable baseline.
4. **Recovery starts at the knockout midpoint with the full reaction list restored.** The program evaluates `knock_final` at step 500, but initializes the recovery from `knock[250]` and runs the unmodified network for 250 steps. Thus the knockout endpoint and recovery initial condition refer to different points on the trajectory, and the recovery dynamics restore the disabled reactions. This can be a declared restoration experiment, but it is not a demonstrated endogenous recovery with the same repair knockout still imposed; nor does the code test return of all concentrations to the original x*.
5. **Recovery also overwrites initial conditions.** In `simulate_network_recover`, every food concentration below 10 is set to 10 before integration; TF is set to 0.1 when below 0.05, even though TF is a non-food species. There is also an ATP top-up rule for values below 1, after the food reset. In H/I/J ATP is food, so the preceding food reset makes that additional rule inactive. The follow-up full-battery check found food resets in all 140 recovery starts and no TF reset in these runs; see `NUMERICAL_PROTOCOL_FOLLOWUP.md` for counts. Resetting food state is distinct from maintaining the same continuous food-input law.
6. **Discrete clipping must be diagnosed.** Each Euler step has `dt=0.05`, followed by hard clipping to `[0,100]`. The very large baseline one-step swings coincide with values at 0 and 100. This shows clipping and time discretization are part of the observed discrete model; whether they create the oscillations requires a step-size/integrator convergence experiment. No physical limit cycle is established by observing this trace alone.

The source also obtains the Phase III related species using `list(related)[:5]` from a set. Even with a seeded random generator, the chosen subset can depend on process hash ordering. This is a reproducibility risk, not proof that the archived Phase III outcomes change. Sort the related species and separately rerun that phase across hash seeds, recording perturbation vectors and traces.

### Examples reproduced from the original scripts

| Network / component | Recorded baseline | Knockout at step 500 | Recovery after midpoint restart | Recorded Phase I |
|---|---:|---:|---:|---|
| H / PYR | 0 | 0 | 100 | pass |
| H / AcCoA | 13.3200 | 0 | 13.2867 | pass |
| I / PYR | 0 | 0 | 2.0983 | pass |
| I / AcCoA | 13.3200 | 0 | 100 | pass |
| J / G6P | 0 | 0 | 7.9733 | pass |
| J / AcCoA | 0 | 0 | 0 | fail |
| J / ASP | 0 | 0 | 100 | pass |

The H/I AcCoA rows settle the earlier *recorded endpoint* disagreement: these outputs label AcCoA passing there, so the prose saying it fails continuously through G–J is incompatible with the archived results. The protocol findings mean the recorded pass should not automatically be interpreted as the manuscript's stated causal-internality test.

## 3. Recommended next investigations, ordered by dependency

1. Specify a viable pre-knockout state and verify it is a steady state (or explicitly formulate a periodic-orbit baseline with phase controls); require every essential coordinate to satisfy the declared viability condition.
2. Trace and justify every permitted external input, knockout operation and recovery rule. Distinguish endogenous recovery under an active knockout from an explicit restoration-control arm. Start both knockout and matched control from the **same verified state**. Avoid silent state resets; if an intervention is intended, record it and its magnitude.
3. Establish stable numerical integration: vary step size and compare against a suitable adaptive solver while preserving nonnegativity/physical constraints. Record clipping activity, residuals, exact time horizons, and all trajectory data.
4. Run complete corrected-control experiments and quantify sensitivity of H/I/J verdicts and Phase III statistics to initial phase, solver and deterministic perturbation selection. Recompute the broader battery only after the protocol is specified. These are proposed investigations; **no new verdict or corrected number is claimed here**.
5. Repair the generic RAF predicate using iterative closure; preserve the verified 6/7 and 16/21 example results; clarify alternative versus conjunctive catalysts and explicitly publish the small-network reaction list.

## 4. Artifacts

- `independent_raf_check.py` — independent food-closure enumeration and node/edge comparison.
- `network_baseline_check.py` and `network_baseline_check_output.txt` — selected original-function reruns, baseline changes and reset inspection.
- `full_phase1_check.py` and `full_phase1_check_output.txt` — all H/I/J phase-I rows reproduced.
- `artifacts/` — downloaded scripts and CSVs; `network_H.csv`, `network_I.csv`, `network_J.csv` — historical comparison outputs.

No manuscript, bibliography, figure, or deposited repository file was changed.
