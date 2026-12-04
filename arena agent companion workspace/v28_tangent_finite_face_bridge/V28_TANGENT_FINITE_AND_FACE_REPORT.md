# v28: a finite-depth lift criterion and selection-sensitive diagnosis

## Constructive theorem

For an exactly specified sequential polyhedral L1 problem and any chosen exact tangent-optimizer history, each lifted inequality slack is `s + εg`. The smallest positive crossing of those affine slacks gives the exact bound-feasibility interval for that selected history. On that interval the lifted history is also stagewise L1-optimal: any original normalized competitor lies in the true tangent feasible set, and the selected tangent minimizer is feasible in the original set. Coordinatewise positive deviation caps are accommodated by additionally checking the selected deviations. No uniqueness is required.

This improves v27's conservative uniform bound by providing a path-specific route from tangent optimization to an actual finite-depth sequence. It does not claim that every optimizer history has the same radius, that crossing a selected path's threshold rules out other solutions, or that an optimizer is a biological dynamical trajectory. Exact tangent optimality and correct activity classification are essential.

## What invalidates the selected iML tangent paths?

Evaluating affine bounds along the v27 tangent vectors identifies the first candidate-specific lower-bound crossings:

- sdhD–nuoG: about 1.1824e-5 forward and 1.1588e-5 reverse, at GCALDD and MALS, whose stored WT slack is approximately 2.36e-7. PPPGO3 crosses at about 9.83e-5 forward and is responsible for the roughly 0.249 violation at depth 0.125.
- zwf–gnd: about 0.01498 forward (GCALDD, GLYCTO2, MALS), 0.18368 reverse (ADNK1).

These are **floating-point, selected-path values**, not exact optimality certificates or global applicability thresholds. The reference mass residual is 3.84e-13 and the active set was classified with 1e-8 tolerance. A numerically feasible lifted candidate need not optimize over the true tangent problem. Results, crossing lists and scripts: `tangent_bridge/order_face_and_slack_*`.

## Selection analysis

For the v27 **fixed selected first-stage references**, minimizing/maximizing biomass on each numerical second-stage L1 face (objective allowed 1e-8 above the numerical optimum) gives:

| sdhD–nuoG case | Forward | Reverse |
|---|---|---|
| Tangent normalized biomass | [−0.461067754, −0.461067734] | [−0.462831635, −0.462831627] |
| Finite depth 0.125 biomass | [0.803191938, 0.803191945] | [0.813317220, 0.813317459] |

The associated conditional forward-minus-reverse sign is positive in the tangent calculation and negative at finite depth. This is numerical evidence under the stated fixed references and relaxed face constraints, not a certified sign over every possible first-stage selector.

To probe that limitation, I sampled seven first-stage references per orientation: the solver-selected reference plus min/max biomass, PPPGO3 and MALS over the numerically near-optimal first-stage face. For each, I re-solved the second stage and probed biomass extrema on its near-optimal face. Combining these **sampled** conditional intervals gives tangent forward-minus-reverse ranges:

- sdhD–nuoG: approximately [0.00176387, 0.00176441].
- zwf–gnd: approximately [−0.01230657, −0.01230635].

These are not global bilevel extrema or proofs of selector independence. The two face caps each allow 1e-8, and some first-reference perturbations change the second-stage optimum; numerical tolerances, near-active bounds and the approximate WT reference remain material. The saved JSON retains each probe, and the output includes solver residuals for the fixed-reference face checks.

## Build and verification

V28 contains the new section and the complete working inputs/evidence; v27 and earlier remain unchanged. The full LaTeX/BibTeX build succeeded at **142 pages**. The final build log reports no undefined references/citations, multiply defined labels, overfull boxes or oversized floats. Hyperref PDF-string warnings remain; typesetting and numerical probes do not certify the theorem independently. Both analysis scripts completed using NumPy 2.3.5, SciPy 1.17.1 and HiGHS; no biological experiment was performed.

## Next work

Find or certify an exactly feasible reference and true active set; establish optimality of selected tangent vectors for that model, then apply the path-specific test with controlled numerical error. To go beyond seven first-stage probes, solve the selection problem globally, or derive upper/lower bounds for its bilevel optimum without assuming that separately optimizing each stage gives a global joint optimum. The connection to actual causal dynamics remains open.
