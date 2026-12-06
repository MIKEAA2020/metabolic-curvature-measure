# Second-round exact selector certificate

## Global result
For the same pinned iML1515 zwf–gnd case at epsilon = 1/8 and 10^-5 first- and joint-stage near-optimality tolerances as the v41 result, the forward-minus-reverse biomass difference is bounded above by

**23936455451/25000000000000 = 0.00095745821804 < 0.000958.**

This covers every exactly feasible near-optimal first-stage choice and every qualifying joint-stage choice. It is smaller than the previous exact bound 0.001002512478697, but remains positive: it proves neither a global negative sign nor an attainable positive difference. It does not establish biological validity.

## Two improvements
1. **Much tighter first-stage feasible objective witnesses.** Two new exactly feasible rational first-stage states have distances from the pinned wild-type reference approximately 3.492308023694519 (forward) and 3.4943357406676596 (reverse). Independently recomputed exact box-dual lower bounds certify their first-stage objective gaps by at most 1.1511426064892691e-9 and 2.695805086823402e-9 respectively. The previous witness gaps for these cases were about 2.0717e-6 and 1.7836e-6. These bounds concern objective gaps, not distance to every optimizer or uniqueness.
2. **Second-round competitor exchange.** Numerical searches at formerly critical leaves 1 and 6 produced six candidate competitors per order. Exact rational reconstruction yielded 12 additional joint-feasible vectors. For each order the enhanced relaxation uses 24 feasible competitors, including the original nine, the previous nine, and six new ones. Nine potentially critical leaves were recomputed; for the other leaves the prior exact bounds were retained. Per leaf the verifier selects the smaller of the old and new independently certified bounds.

## Proof and reproducibility
`verify_first_stage_witness.py` checks the rational witness balances, intervention bounds, distances, and L1 dual lower bounds directly. Since a feasible witness has objective at least the optimum, its objective plus 10^-5 safely contains the true near-optimal sublevel. The v41 tree's original boxes remain valid supersets, even when the tighter sublevel is imposed inside a new leaf relaxation.

`verify_round2_branch_global_bound.py` runs the previous exact global verifier and the new witness checker, rechecks branch coverage and pruned leaves, and independently checks all 24 joint competitors used in each recomputed leaf. It then applies rational weak duality with finite-box residual corrections and upward-rounded rational summands. Numerical LP outputs provide only candidate multipliers. Old leaf bounds remain valid for the desired near-optimal class; taking the minimum of two valid upper bounds per leaf is valid. Two full runs passed. The maximum certified forward component occurs on leaf 4: 435970379613703/500000000000000. The maximum certified negative reverse component occurs on leaf 8: -435491650504683/500000000000000. Their sum is the bound above.

From this directory, with the complete v41 package at `/home/user/companion_v41`, run `OPENBLAS_NUM_THREADS=1 python3 verify_round2_branch_global_bound.py`. Relevant outputs are `verified_first_stage_witnesses.json`, `round2_repaired_competitors.json`, `round2_dual_*.npz`, `verified_round2_branch_global_bound.json`, and the corresponding scripts/logs. The v41 manuscript PDF is not modified by this post-v41 result.

## Remaining bottleneck
The worst leaves moved again, to 4 and 8. Their still-positive combined outer bound leaves a real proof gap. Further competitor exchange, branching or exact sign-pattern optimization must be accompanied by exact verification; additional sampled negative differences alone cannot resolve it.
