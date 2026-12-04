# v25 — pinned metabolic-model closed-loop comparison

## What was done

This is a new version continuing from v24. The pinned iML1515 model (2,719 reactions; 1,919 metabolites) and archived WT reference are used to compare **stateful successive adjustments** around closed control-setting loops against a **memoryless fixed-reference selector**. The tested pairs are sdhD–nuoG (`b0722,b2283`) and zwf–gnd (`b1852,b2029`), chosen from the existing M4a analysis. They are not an independently selected validation set.

For each pair and depth 0.125, 0.0625 or 0.03125, the forward control settings are first gene, both genes, second gene, neither; the reverse interchanges genes. The intermediate constraints are the archived WT-relative bound interpolation, which is not asserted to be a physical gene-dose law. At each stage the selected steady flux minimizes either unweighted L1 distance or unweighted squared L2 distance from the immediately preceding flux. The LP has the archive's deviation-variable caps; the strictly convex QP is a different selector. All four stages, including both release stages, were actually solved. Joint Boolean GPR evaluation equals the union of single-disabled sets for these two specific pairs; this does not hold for all archived pairs.

The model biomass flux is used as readout. A deliberately illustrative safety margin is biomass flux minus half of the archived WT value (WT 0.87699721; threshold 0.43849861). Margin positivity is checked **at the five computed states**, not between interventions; it is not evidence of biological viability.

## Results at depth 0.125

| Pair | Selector | Forward − reverse biomass flux | L1 distance between final fluxes | Minimum discrete margin |
|---|---:|---:|---:|---:|
| sdhD–nuoG | L1 | −0.0101255 | 12.64976 | 0.36469 |
| sdhD–nuoG | L2 | −0.0114128 | 10.97233 | 0.28701 |
| zwf–gnd | L1 | −0.0015420 | 2.10553 | 0.43287 |
| zwf–gnd | L2 | −0.0049726 | 2.08443 | 0.41201 |

All four sign comparisons are negative across the three tested depths; the finite-grid sdhD–nuoG L1 biomass-difference log–log slope is 0.994. Neither three points nor a retained sign across two selectors establish an asymptotic law, a selector-independent magnitude, or biological causation. A reset-to-WT-anchor baseline at the restored bounds has exactly the WT state in exact arithmetic; the L1 numerical solve reproduced it with L1 deviation 2.88e−14.

The v25 manuscript places these results in `rem:metabolic-loop-v25`, links them to the v24 memoryless-selection theorem, and adds `metabolic_closed_loop_v25.png`. The diagram and discussion distinguish these noninvertible discrete projection updates from the smooth Fisher transport and the engineered kinetic realization.

## Numerical limits and selector sensitivity

- L1 mass-balance residuals were at most 9.53e−13; release changes were at most 4.05e−12 in L1. These are numerical results, not exact optimality certificates.
- Pinning each numerically found second-stage L1 optimum and minimizing/maximizing biomass gave effectively identical biomass to solver tolerance at depths 0.125 and 0.03125, **conditional on the particular selected first-stage reference**. In the sdhD–nuoG depth-0.125 test, five other numerically pinned first-stage optimum probes per orientation gave final biomass 0.80308–0.80321 forward versus 0.81331–0.81332 reverse. This is a finite sample, not proof of extrema over all possible references.
- OSQP returned acceptable solver statuses at default tolerances, but the largest reported bound violation was 1.59e−6. Its repeated release solves produced L1 numerical changes up to 0.00482, despite exact projections being identity on an exactly feasible anchor. The L2 fixed-WT baseline itself moved biomass by −0.000271 numerically, exposing an important tolerance limitation. A stricter two-depth sdhD–nuoG check returned −0.0113323 at depth 0.125; some release solves hit the iteration limit with `solved inaccurate`. The QP results should be interpreted as approximate sensitivity comparisons only.
- The 0.5-WT threshold, adjustment objectives, intervention sizes, and genes are selected model assumptions, not preregistered biological validation. The experiment lacks continuous-time kinetics and has no independently measured concentrations or growth outcomes. Its noninvertible projection maps do not automatically satisfy smooth area-order holonomy hypotheses. A first-order finite-grid trend can arise from active-set/nonsmooth effects.

## Reproducibility and artifacts

`metabolic_loop/` contains the pinned model and WT reference, copied GPR parser, scripts, full JSON results, solver logs, face and first-stage tie probes, strict-tolerance check, baseline, and figure generator. The inputs have SHA-256 `009bcd4030ff221e041eefb6ce7609bce239743c7d6fcb63556bf7e46764e256` (model) and `23d1c4875eefd552c062d8c628b70493cd31db3394a1ec20b4e9a9ba9a4b8c8a` (WT). This run used NumPy 2.3.5, SciPy 1.17.1 and OSQP 1.1.3. The copied, relative-path baseline and L1 optimal-face scripts were rerun successfully from this directory. Their logs are retained. The longer tighter L2 test includes inaccurate statuses; they are not silently discarded.

Repeated pdflatex builds succeeded; the last pass reports no undefined references/citations, duplicate labels, or overfull-box warnings. The manuscript has 137 pages; a separate source scan found 414 labels and no missing standard references. This is not a complete mathematical or empirical audit. Earlier v21–v24 sources and PDFs remain intact.

## Scientifically meaningful next step

Supply a genuine stateful kinetic or experimentally measured adjustment law linking feasible fluxes to pools and time, with independently specified interventions, measured readouts, pathwise viability controls and a held-out protocol. The v24 engineered kinetics proves a model-existence bridge, but has not been fitted to the iML1515 flux changes here. Without that additional link the present result is an explicit, testable **optimization-model** order effect, not a biological holonomy measurement.
