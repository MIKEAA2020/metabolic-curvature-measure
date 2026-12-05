# Adaptive and full-root-ranked interval certification

## Outcome

The global first-stage order sign remains **unresolved**. This pass produced **428 new, independently verified exact coordinate inequalities** (upper and lower bounds for 214 reaction-coordinate/order pairs). Together with earlier checks, the certificate sets cover **321 distinct pairs**: 160 forward and 161 reverse, or 642 distinct directional inequalities. A small overlap among earlier sets accounts for the difference between the 648 stored inequalities and 642 distinct ones. Each inequality holds on the declared exact first-stage sublevel, not just for sampled anchors.

In a numerical root LP using these exact certified intervals, outward-converted for the experiment, and conservative gap-based intervals elsewhere, the forward and negative-reverse components were approximately 0.8760325789 and −0.8557232217. Their sum is **+0.0203093572**, down from +0.0738105409 before this pass. The LP solutions are floating-point and not exactly certified, and the sum is still positive. It is not a certified global bound, a proof of negative sign, or an attainable sign-changing example.

## Batches and what they revealed

| Interval set | Distinct pairs, forward/reverse | Numerical component sum |
|---|---:|---:|
| Previously certified | 51 / 56 | +0.0738105409 |
| First adaptive batch | 101 / 106 | +0.0523230351 |
| Additional positive-score adaptive candidates | 110 / 111 | +0.0522347291 |
| Full-root-ranked remainder batch | 160 / 161 | **+0.0203093572** |

The adaptive ranking evaluated candidate refinement effects at the current conservative-plus-certified numerical solution. After the first batch, this score yielded only nine forward and five reverse positive-score candidates; their certification barely improved the numerical root bound. An alternative local score also produced very few candidates. This is a **failure of the local ranking to drive sufficient global improvement**, not a proof that other intervals are unimportant.

As a fallback, we returned to the ranking computed from the fully numerical-FVA root LP and certified the next 50 previously uncertified coordinates per order. That batch reduced the numerical estimate by about 0.03193, much more than the 14-coordinate second adaptive batch. However, root ranking and its apparent effects are floating-point heuristics; branch active sets can differ and no numerical screening proves any interval redundant.

## Verification and reproducibility

From the v37 manuscript root:

```
python3 global_selector_explore/verify_adaptive_coordinates.py
python3 global_selector_explore/verify_adaptive2_coordinates.py
python3 global_selector_explore/verify_remainder_coordinates.py
```

The three new verifiers checked 200, 28, and 200 inequalities, respectively. They invoke the independent exact base verifier and reconstruct each rational box-dual bound. The compressed candidate duals use `.json.xz`; `DUAL_REPACK_PROVENANCE.json` records lossless repacking of earlier `.json.gz` files after their independent GitHub backup. `sparse_fva_remainder_certified.py` reproduces the final numerical root experiment. Construction requires highspy; exact verification does not.

All first-stage bounds refer to the exact sublevel `||x−a||₁≤U+10⁻⁵`, with the model and repaired inputs fixed as in the v36/v37 artifacts. This sublevel includes every 10⁻⁵-near-optimal first-stage choice. No claim about every possible first-stage selection follows unless the intended first-stage selection rule imposes that sublevel.

## Remaining work

Continue batch certification where it is effective, preferably exploiting exact stoichiometric equalities and shared dual structure rather than storing one large multiplier vector per coordinate. The fully numerical root relaxation still has a positive estimate around +0.000478; even after certifying all needed intervals one would need tighter competitors, branching or another relaxation, followed by exact outer-LP and branch certificates, to prove the sign. A rigorously verified attainable counterexample is an alternative, but the positive relaxation estimate is not one. No manuscript theorem or PDF has changed.
