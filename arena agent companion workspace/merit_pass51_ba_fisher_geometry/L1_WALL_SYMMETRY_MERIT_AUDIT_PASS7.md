# L1, wall and symmetry merit examination — pass 7

## Adjudication

The two finite-dimensional L1 calculations and the kink–wall constructions provide explicit consistency checks and counterexamples. They do not establish that the deposited M4a sequential adjustment has that kink, that its mismatch equals a physical wall transport, or that a flux-derived kink canonically determines the connection. They properly remain in the supplement. The main manuscript already carries the more general LP tangent conditions, finite-group symmetrization, exchange constraint, and ordinary-equivariance obstruction; moving the selected examples back would not close those application-specific gaps.

The toy example nevertheless exposed a real general selection issue: an invariant linear secondary objective can be constant on a convex optimum set, so symmetry alone does not give a unique selection. Averaging selected optima preserves primary optimality and equivariance, but depends on the initial selector. The competing concern that this leaves no principled unique option has a substantive resolution: select the minimum of an invariant strictly convex quadratic on a closed convex primary optimum set.

## Main-manuscript strengthening

Added a general corollary for finite-group-covariant convex adjustment problems: average any positive-definite inner product over the group and choose the unique minimum-norm primary optimum. Coercivity and strict convexity ensure existence and uniqueness even for unbounded closed optimal sets; invariance and covariance imply equivariance. The construction depends on the chosen inner product and is not a canonical physical selector.

Pointwise uniqueness does not automatically deliver the continuity or tangent-map hypotheses needed by the sequential LP bridge. The proof now gives an explicit counterexample: minimize a v over v in [-1,1], whose minimum-norm optimum jumps between 1 and -1 as a crosses zero. Thus no unsupported identification with the earlier locally uniform tangent theorem has been made.

Strengthened the exchange result: all invariant observables, including nonlinear ones, agree exactly at the two exchanged endpoints; linear invariant observables also annihilate the mismatch vector. The vector itself can remain nonzero.

## Checks and remaining dependency

Rechecked the supplement's two L1 optimizations, orientation/sign of the selected translation transport, distinction between ordinary and twisted kink equivariance, and symmetry-blind linear readout. Their conclusions are conditional on their stated constructed models. Both source files compile: main PDF 90 pages and supplement PDF 15 pages. Final logs contain no matches for undefined references/citations, multiply defined labels, overfull boxes or oversized floats.

This does not verify symmetry, optimal-set regularity, tangent limits, or a wall transport law for the deposited M4a setup. Those are still necessary for an application-level bridge. This was a targeted pass; the overall merit audit remains unfinished.
