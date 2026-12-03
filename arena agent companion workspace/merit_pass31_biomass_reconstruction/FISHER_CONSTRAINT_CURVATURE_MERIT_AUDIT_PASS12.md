# Fisher lift and curvature merit examination — pass 12

## Scope and adjudication

This pass resumes the main-manuscript examination at the smooth-stratum Fisher-minimal lift and its dependency on the typed viability curvature. It incorporates the prior pass-14 repairs: simplex tangency, active-set regularity, endpoint/pathwise separation and the conditional status of an associated principal connection. The Fisher lift is retained; neither identifying it with an application connection nor extending it through switching walls is assumed.

## Root-level result added

Horizontal lifts preserve every active constraint, so their vertical curvature bracket is tangent to the active-constraint level: J_y F = 0. Consequently any positive margin depending only on the base and those active constraint values has zero vertical curvature pairing, and a family of such margins gives zero viability-weighted curvature even if the connection curvature is nonzero. If the number of independent active constraints equals the simplex dimension, the vertical tangent itself is zero and hence so is the curvature action.

This clarifies an internal dependency: to obtain a nonzero curvature-weighted margin response on a constrained stratum, the declared margin must have a nonzero differential in a constraint-preserving vertical direction actually reached by curvature. A geometric curvature or a positive margin alone does not provide that response. The statement does not rule out other margins, wall effects, auxiliary-state effects, or physical viability mechanisms.

## Nontrivial witness

Added a local three-outcome Fisher-simplex example, with one active constraint, whose Fisher-minimal curvature bracket at the stated point is (3/4) partial_y. A margin depending only on the fixed constraint is blind to it, whereas b-y has nonzero vertical pairing. This is a mathematical witness for the distinction, not a claim about an application margin. The proposition is propagated into the conclusion and operational-instantiation discussion.

## Verification and limits

- `checks/fisher_constraint_curvature_pass12.py` checks the Fisher matrix, minimal-lift constraint, JF=0, curvature bracket and margin pairing by exact symbolic calculation. Output: `fisher_constraint_curvature_checks.txt`.
- Re-ran the prior simplex KKT regression: 100 random tangent, constraint and stationarity checks and the ambient-normalization counterexample passed.
- Structural reconciliation audit reports all 37 historical anchors retained, no missing or duplicate local labels, and all figures present.
- Main PDF built successfully in two final LaTeX passes, 92 pages; supplement remains 15 pages. Searched final logs contain no unresolved references/citations, duplicate labels, overfull boxes or oversized floats.

This is a targeted mathematical pass, not an independent audit of the entire paper. Global stratified gluing, connection/margin identification and empirical claims remain open.
