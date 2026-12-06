# v36: certified near-optimality and conditional selection robustness

## Result

V35 established exact feasibility and proximity but did not certify objective quality. V36 supplies independently verified rational primal–dual bounds for all **24 repaired first- and joint-stage L1 adjustments**. For each stage, the repaired point's objective is an exact upper bound on the optimum and a rational dual construction gives a rigorous lower bound. The largest first-stage gap is approximately **5.05657×10⁻⁶**, strictly <6×10⁻⁶; the largest joint-stage gap, relative to its own repaired first-stage anchor, is approximately **3.13752×10⁻⁵**, strictly <32×10⁻⁶. The releases are exact identity projections.

This establishes quantitative near-optimality, not exact optimality. All numbers are absolute L1 objective gaps in the specified model's flux units.

## Stronger result: all near-optimal joint choices at fixed anchors

Fix each repaired first-stage anchor. For the next joint intervention, consider **all** feasible points whose L1 adjustment objective is within 10⁻⁵ of the exact optimum for that fixed anchor. This includes all exact joint-stage minimizers. Exact rational upper bounds on forward biomass and lower bounds on reverse biomass prove that every forward–reverse combination has a strictly negative difference in all six cases:

| Pair | Depth | Certified upper bound for forward minus reverse biomass, rounded upward |
|---|---:|---:|
| sdhD–nuoG | 1/8 | −0.0099217 |
| sdhD–nuoG | 1/16 | −0.0049681 |
| sdhD–nuoG | 1/32 | −0.0024980 |
| zwf–gnd | 1/8 | −0.0015223 |
| zwf–gnd | 1/16 | −0.0007552 |
| zwf–gnd | 1/32 | −0.0003745 |

The exact checker also verifies the joint intervention box is contained in both individual-intervention and baseline boxes for every case, so exact distance-minimizing releases retain any such joint state.

This is a robust **second-stage** selection statement, conditional on the stated first-stage anchors. Those anchors are themselves certified <6×10⁻⁶ suboptimal, but the result does **not** quantify over all first-stage exact or near-optimal choices. Nor must every member of the enlarged joint-stage class be close to the archived endpoint.

## Conditional dynamical transfer for the entire class

For any such forward and reverse joint choices, use the repaired initial and first-stage states, then the chosen joint states, and exact identity releases; interpolate fluxes and bounds with common smoothsteps over four equal stages. The constrained tracking solution exists uniquely under the paper's exact hypotheses. With zero disturbance and initial error, the final biomass difference remains negative for K=kT≥5; for K≥88 all-times positive biomass margin is also guaranteed.

The exact verifier bounds the changing-stage reference norms by 8 and 21, respectively, and all possible reference biomass margins by >0.36. For K=5 it uses `exp(-5)<1/100` and `J(5)<3/20` to derive a rational uniform endpoint-error bound for the entire near-optimal class. Each is strictly smaller than its certified worst-case order margin. The K bounds are conservative ideal-controller conditions, **not** biological rate measurements.

## Certificate method and reproducibility

For any feasible `Sv=0, l≤v≤u`, anchor `a`, `|h|≤1`, and arbitrary λ, the exact quantity `Σ min((h+Sᵀλ)l,(h+Sᵀλ)u) − hᵀa` is a lower bound on `||v−a||₁`. A related box inequality bounds a readout on any L1 sublevel. The submitted dual vectors were found numerically, but the independent verifier uses exact rational arithmetic and validates these inequalities directly; it does not trust solver status. For robust bounds it uses the repaired objective U plus 10⁻⁵ as a sublevel radius. Since the unknown optimum is ≤U, this sublevel contains every 10⁻⁵-near-optimal point.

Run from `/home/user/companion_v36`:

```
python3 optimality_certificates/verify_certificates.py
python3 selected_repair/verify_selected_exact.py
```

The compressed rational duals, summary, construction programs and outputs are in `optimality_certificates/`; exact path witnesses are in `selected_repair/`. The verifier independently evaluates gene rules using Python's Boolean AST, checks primal feasibility and joint-box nesting, and recomputes every claimed dual bound and tracking comparison. Model JSON numeric tokens are exact decimal rationals, archived WT binary64 values are exact binary rationals, and intervention scaling is exact; this may differ in the last bits from floating-point historical bounds.

## Remaining open problems

Exact global optimality of each repaired point and robustness over **all first-stage** selections remain unproved. The v33 complete complementarity formulation is exact in principle but may be exponentially large. None of these model calculations is independent biological validation or proof of identified physiological dynamics. Broadening the result requires certified global first-stage analysis, or a counterexample, not simply a smaller reported numerical gap.

## Build and workspace

The main manuscript and supplement compiled to 156 and 16 pages, respectively, with no final undefined reference/citation, duplicate-label or overfull-box warnings. The heuristic source audit found 454 labels and 641 references without missing refs, wrong ref types, missing cited entries/figures, or detected theorem-like blocks without immediate proof. V34 and v35 PDFs are retained locally. To create headroom, the v33 PDF and 45 older duplicate figures were pruned only after matching freshly downloaded immutable GitHub copies; source versions remain. `optimality_certificates/HEADROOM_V36_CLEANUP.json` records every removed path and restore URL.
