# Extended branch certificate: competitor exchange

## Result
For the same pinned iML1515 zwf–gnd case, epsilon = 1/8, first-stage sublevels and 10^-5 joint-stage tolerance as the v41 exhaustive certificate, every declared forward–reverse combination satisfies

**biomass difference ≤ 1002512478697/1000000000000000 = 0.001002512478697 < 0.001003.**

This is a rigorous improvement over v41's 0.001078820995141 bound. Both are positive. Neither proves a negative sign nor a feasible positive counterexample; biological validation is outside this calculation.

## Construction and verification
Numerical competitor exchange on v41 leaves 0 and 5 generated nine candidate joint-feasible vectors for each order. `repair_leaf_competitors.py` reconstructed these as rational vectors (18 total). They were then added to the nine pre-existing rational competitors per order. The LP candidate generator `build_extended_leaf_duals.py` generated multipliers for all 16 existing v41 leaves with these 18 competitors per order.

`verify_extended_branch_global_bound.py` independently replays the v41 split coverage, exact pruning and rational interval deductions, and independently checks exact balances and joint-box constraints of **every** competitor it uses. For every surviving leaf it checks dual residuals in rational arithmetic with finite-box corrections and conservatively rounded summands. Its input multipliers and numerical search are suggestions only; solver status and floating objective values do not constitute the proof. The verifier was run twice successfully, with the second run explicitly testing the <0.001003 threshold. See `verify_extended_branch_global_bound_output.txt` and `verified_extended_branch_global_bound.json`.

The maximum certified forward bound occurs at leaf 1: 435982578253361/500000000000000. The maximum certified negative-reverse bound occurs at leaf 6: -34838505761121/40000000000000. Their sum gives the result. As in v41, the two separate first-stage trees cover all declared choices; the proof makes no assumption that a positive relaxation bound is attainable.

## Implications and limits
The worst leaf moved from 0 to 1 forward and from 5 to 6 reverse, showing that improvements targeted at one leaf expose other bottlenecks. The additional competitors reduce the certified upper bound by about 7.07% relative to v41, but do not close the sign gap. Branch-local exchange plus exact reconstruction is therefore a validated strengthening mechanism, not a resolution of the original sign problem. Candidate LP exploration and reconstruction do not themselves prove selector near-optimality, and the competitors need only be exactly feasible, not optimal.

## Reproduction
The verifier depends on the complete v41 package at `/home/user/companion_v41`, including its pinned data and tree, and on this folder's rational competitors and multiplier files. From this folder run:

`OPENBLAS_NUM_THREADS=1 python3 verify_extended_branch_global_bound.py`

This certificate is a post-v41 research result; the v41 PDF and its release manifest have not been modified to incorporate it. The v41 baseline was backed up at commit `da6ecab42d676d4e478bb947845a636b61554f59`.
