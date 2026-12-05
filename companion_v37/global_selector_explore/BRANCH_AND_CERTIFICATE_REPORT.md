# Global first-stage follow-up: branching and exact coordinate certificates

## Outcome

The global first-stage order-sign question is **still open**. A numerical best-bound branching experiment tightened the zwf–gnd, ε=1/8 outer-relaxation estimate from approximately **+0.00047752** to **+0.00027728** after 30 binary splits. The bound remains positive, so the experiment does not decide the sign. More importantly, its underlying coordinate FVA intervals and branch LP solutions are not yet completely certified. The value is a numerical diagnostic, not a mathematical global upper bound, and is not a sign-changing witness.

Independently, this pass constructed and verified **20 exact rational coordinate bounds for 10 first-stage reaction coordinates**, chosen from branches encountered in that search. They apply to every exactly feasible first-stage point in the sublevel `||x−a||₁ ≤ U+10⁻⁵`, where a is the rational repaired initial state and U is the corresponding repaired first-stage objective. This sublevel contains all 10⁻⁵-near-optimal first-stage choices. It does not cover the full set of coordinate bounds needed by the numerical global relaxation.

## Exact coordinate examples

These intervals are deliberately rounded **outward**; the stored rational inequalities, not these decimals, are the certificates.

| Order | Reaction | Certified containing interval |
|---|---|---|
| Forward | NADH16pp | [37.7158011, 37.7177547] |
| Forward | FACOAL160t2pp | [0, 0.000352111] |
| Reverse | GMPS | [0.2127732, 0.2130733] |
| Reverse | EX_xtsn_e | [0.0002376241, 0.0005375921] |
| Reverse | EX_h_e | [8.0626576, 8.0629169] |
| Reverse | DASYN161 | [0.0657690, 0.0659684] |

The complete ten-coordinate exact results (two forward, eight reverse), compressed dual vectors and verification code are `verified_branch_coordinate_summary.json`, `branch_coordinate_duals.json.gz`, and `verify_branch_coordinates.py`. From the manuscript root:

```
python3 global_selector_explore/verify_branch_coordinates.py
```

The verifier invokes the independent v36 exact base-certificate verifier first, reconstructs the coordinate bounds using Python rational arithmetic, and checks 20 new coordinate dual inequalities without trusting the numerical LP status. The initial coordinate box is tightened using the nonnegative coordinate contributions to the certified first-stage primal–dual gap; the resulting dual readout bounds apply to the entire declared sublevel, not only sampled anchors. Model and control input interpretation remains that of v34–v37.

## Numerical branch experiment and limitations

The search uses the nine separately verified exact joint competitors per order from the prior follow-up. It splits a coordinate at a competitor value when the distance secant is loose, resolves child LPs and prioritizes the currently largest bound. Each split covers the parent interval mathematically, but the implementation used numerical FVA endpoints and floating-point LP computations. Its 30 splits produced 60 numerically optimal child solves, with two splits on the forward side and 28 on the reverse side. Total reported time was about 431 seconds. Final numerical component bounds were approximately 0.8718815684 for forward and −0.8716042843 for negative reverse biomass; their sum is +0.0002772841.

The search's `branch_global_search.py`, full log and JSON tree are preserved. To turn it into a certificate one must provide rigorously valid intervals for every coordinate used in the secant relaxation, prove coverage of each branch using exact split values, and verify every relevant leaf bound or infeasibility certificate. The 20 exact coordinate bounds here are a start, not a substitute for the other screened bounds. As in the prior report, the numerical relaxation being positive says nothing about whether a positive difference is achievable.

## Next promising direction

The first 30 branches mostly subdivided the reverse problem, and several yielded nearly identical leaf bounds. Better branching or a different dual/competitor strategy may be more efficient than indefinitely expanding the tree. Exact interval certification can be prioritized by coordinates that materially affect the optimized secants; FVA bounds for the remaining coordinates must remain conservative until verified. Either a certified negative upper bound or an exactly feasible, sequentially optimal/near-optimal sign-changing construction would resolve the declared model question. Neither would independently establish biological causation or physiological kinetics.

No manuscript theorem or PDF was altered by this follow-up; v37's local-neighborhood result remains the strongest certified selection sign statement.
