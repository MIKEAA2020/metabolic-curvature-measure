# Bregman–Noether merit examination — pass 13

## Adjudication and root correction

The prior affine-Jacobian repair was necessary, but the section still presented a mechanical Noether theorem as though it automatically governed information-theoretic adaptation and supplied curvature covariance. Those are different dependencies. The main text now states the theorem for its specified mechanical action, treats the rate–distortion objective separately, and keeps connection/state-map equivariance as a separate condition. Objective invariance alone supplies neither Euler–Lagrange dynamics nor a conserved momentum.

The previous proposition also called the Hessian a metric while assuming only strict convexity. This is insufficient: q^4 is strictly convex but has zero Hessian at zero. The theorem now explicitly requires a positive-definite Hessian. The operational precondition check also acknowledges that completeness and global hypotheses must be verified, and that finite samples do not prove them.

## Strengthening, rather than narrowing

- Removed the unnecessary affine restriction on the Noether vector field: any complete smooth Hessian-metric isometry preserving the potential gives the same conserved momentum. The affine restriction belongs to the divergence/metric comparison, not to Noether's theorem itself.
- Strengthened the affine Bregman result from a sufficient condition to an exact equivalence: fixed-generator divergence invariance, an affine increment of the generator, and preservation of the Hessian under affine pullback are equivalent on the stated convex domain.
- Added a complete nonlinear Hessian isometry that does not preserve the fixed-generator Bregman divergence. This explicitly separates the wider valid Noether symmetry class from the affine divergence-invariance criterion. Potential invariance remains necessary for the stated mechanical current.
- Propagated the distinction into the contribution summary; the Bregman-budget baseline obstruction from the earlier envelope pass remains intact.

## Verification and remaining scope

`checks/bregman_noether_pass13.py` symbolically verifies the metric, Killing condition, nonzero divergence derivative for the nonlinear flow, the degenerate-Hessian counterexample and an affine example; output is `bregman_noether_checks_pass13.txt`. This checks the examples, not an application-specific adaptation law. The structural audit retains all 37 historical reconciliation anchors and finds no missing/duplicate local labels or absent figures. A full LaTeX/BibTeX cycle and final LaTeX passes succeeded; main PDF 92 pages and supplement 15 pages, with none of the searched reference, citation, duplicate-label, overfull or oversized-float warnings.

Establishing a variational dynamics and continuous symmetry for the intended informational or physical model, and verifying its connection and state-map equivariance, remain open. This is a targeted pass; the wider manuscript merit audit is unfinished.
