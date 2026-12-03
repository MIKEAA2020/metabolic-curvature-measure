# Parametric LP and sequential-adjustment merit examination — pass 14

## Reconciliation and adjudication

The existing parametric-LP theorem supplies an exact piecewise-affine tangent map under fixed matrix and objective, local feasibility, finite optima and uniqueness of the declared output. The earlier lexicographic theorem supplies one explicitly selected route when the primary optimizer is nonunique, but it can change the tangent and is not the archived M4a solver's selection rule. The archived scalar slopes do not independently prove a vector tangent, LP hypotheses, or connection with physical transport. These conclusions are retained.

A missing practical dependency was a way to carry the conditional tangent result into a finite-scale comparison without silently treating computed outputs as exact. This pass adds such an error budget, while making no unsupported claim that numerical error bounds for M4a have been certified.

## Results added

1. On a convex compact parameter domain, the LP tangent map is Lipschitz with an explicit upper bound: the largest induced norm of the finite affine slopes arising from baseline-optimal dual-feasible bases. The proof partitions each line segment across the finite polyhedral basis regions. Degeneracy and nonunique auxiliary variables remain allowed; unique declared output is still required.
2. A finite-scale mismatch bound separates the two first-arm tangent errors from the subsequent-adjustment error. If the limiting subsequent map has Lipschitz bound Lambda, the normalized mismatch error is at most Lambda(e_i+e_j)+2e_ij. This also bounds the scalar norm error. Fixed absolute endpoint errors can be amplified by division by epsilon; no universal solver or feasibility certificate is claimed.
3. Propagated the conditional error-budget route into the L1-MOMA bridge, explicitly requiring separately certified model and numerical errors.

## Verification

An exact-rational two-variable LP yields P(z)=max(z,0), with candidate-slope Lipschitz bound one; the check tests the error budget and the growth of a fixed absolute uncertainty after normalization. See `checks/lp_tangent_error_pass14.py` and `lp_tangent_error_checks_pass14.txt`. Prior LP tangent and lexicographic toy regressions passed; these are not reruns of the deposited M4a optimization. The structural audit retains all 37 historical anchors with no missing/duplicate local labels or missing figures.

The main manuscript compiled successfully in two final LaTeX passes, 93 pages; the unchanged supplement is 15 pages. The searched final logs contain no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. Application-specific uniqueness, feasible/optimal solver certificates and vector-limit hypotheses remain unverified. The wider manuscript merit audit remains unfinished.
