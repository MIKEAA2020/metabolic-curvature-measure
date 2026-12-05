# Sparse interval screening and exact coordinate certificates

## Result

This pass tested whether the global first-stage relaxation can dispense with most of the numerically screened coordinate intervals. The result is mixed: **a large fraction can be removed in the numerical root experiment without appreciably changing its objective, but hundreds remain influential**, and the global sign remains unresolved.

Separately, an independent rational verifier checked **200 new coordinate inequalities**: upper and lower bounds for 50 reaction-coordinate/order pairs in each direction. Together with the 20 inequalities from the previous pass, the two certificate sets cover **107 distinct coordinate/order pairs**, 51 forward and 56 reverse (214 distinct direction-specific inequalities). All apply throughout the same exactly specified first-stage objective sublevel, not merely to sampled first-stage anchors.

## Active-set experiment

At the root of the nine-competitor numerical relaxation, 994 forward and 982 reverse coordinates had intervals strictly tightened by the numerical FVA screen relative to the conservative first-stage dual-gap bounds. A floating-point active-set screen retained 398 forward and 427 reverse tightened intervals, reverting the others to conservative bounds. The resulting numerical component bounds changed from 0.8719440069113 to 0.8719440070624 and from −0.8714664896089 to −0.8714664895296, respectively. Their sum changed by less than 3×10⁻¹⁰. This is a *root-only numerical observation*, not an exact redundancy proof: numerical dual degeneracy and tolerances matter, and new active coordinates could appear after branching. The retained lists and code are `sparse_fva_screen_results.json` and `sparse_fva_screen.py`.

A numerical influence score combined reduced-cost effects with changes to active secant rows when reverting a bound. It ranked candidate intervals for exact certification; this is a heuristic ranking, not a proven additive error estimate. The top 50 per order were then certified independently of the ranking.

## How far do the exact intervals get?

Using **only** the 107 distinct verified coordinate/order pairs (outward-rounded for the numerical experiment) and conservative dual-gap intervals elsewhere, the numerical root LP returned component values 0.8892195431 and −0.8154090022, for a difference estimate **+0.0738105409**. With the 10 previously certified coordinate/order pairs alone, the corresponding estimate was approximately +2.8189391. Thus the new exact intervals materially tighten this relaxation, but not nearly enough to establish the negative sign. These are floating-point LP outputs, not certified outer LP bounds; no sign claim follows.

## Exact verification

`certify_ranked_coordinates.py` uses HiGHS to propose coordinate duals, rounds candidate multipliers to rational decimals, and constructs conservative exact upper bounds. `verify_ranked_coordinates.py` separately invokes the prior independent exact base verifier, reconstructs the conservative gap-based interval box, and verifies each inequality using rational arithmetic. It does not trust solver status or the heuristic score. The exact certificate vectors are in `ranked_coordinate_duals.json.gz`; exact values are in `verified_ranked_coordinate_summary.json`.

From the manuscript root:

```
python3 global_selector_explore/verify_ranked_coordinates.py
python3 global_selector_explore/verify_branch_coordinates.py
```

Construction additionally requires highspy 1.16.1; verification does not. The exact interval semantics and numerical competitors are as in `BRANCH_AND_CERTIFICATE_REPORT.md` and `GLOBAL_SELECTION_FOLLOWUP.md`.

## Remaining work

1. Select and certify additional interval constraints, ideally adaptively from the *conservative-plus-certified* relaxation, rather than relying solely on the all-FVA active set. Reassess the root after each batch; 825 numerical root-active tightened intervals show that a very small certificate set is not yet supported by the evidence.
2. Once the conservative-plus-certified numerical upper bound approaches or crosses zero, generate and independently check exact outer LP duals, including rigorous coefficient construction and bounded residual correction. If branching is used, check split coverage and every necessary leaf or infeasibility certificate.
3. If bounds cannot close, seek an exact sequential near-optimal counterexample instead. An outer bound that remains positive is not such a counterexample.

No manuscript theorem or PDF was changed. The v37 local-anchor theorem remains the strongest certified selection-robust sign claim; neither the numerical values above nor the coordinate certificates alone establish a global sign or a biological validation.
