# Higher-rank Zeno survival merit examination — pass 22

## Reconciliation

Earlier work correctly distinguished single-interval quadratic survival loss, fixed-total-time linear loss in the measurement interval, internal motion within higher-rank projected subspaces, and the separate nonselective trace-distance observable in Claim G. It stated that the higher-rank leading loss depends on leakage along projected motion but did not give its coefficient. This pass closes that stated mathematical dependency under the same finite-dimensional unitary and repeated-projection assumptions.

## Result

For a projected initial state, the all-success survival deficit at fixed total time t has leading coefficient

    integral_0^t tr[ P H (I-P) H P rho_s ] ds,

multiplied by the measurement interval tau, with an O(tau^2) remainder. Here rho_s evolves under the internal projected Hamiltonian PHP. The proof telescopes unnormalized one-step losses and uses uniform finite-time product and Riemann-sum estimates. Rank one recovers the existing energy-variance formula; zero leakage operator makes the projected subspace reducing and all projections succeed. A positive integral yields genuinely linear leading loss, while no universal nonzero coefficient is asserted.

The result is for postselected survival; Claim G's deposited observable is a single-interval nonselective trace distance and is not replaced by this coefficient. No general dissipative, state-dependent feedback, semantic optic, or biological model is inferred.

## Verification

`checks/zeno_higher_rank_pass22.py` independently evaluates a rank-two projection in a three-level model. The computed (1-p_N)/tau converges toward the integral coefficient approximately 0.352093, with decreasing second-order residual; a block-diagonal no-leakage case has unit survival to floating-point tolerance. The previous depolarizing-scaling check was rerun, including nontrivial internal motion with unit success. These finite-model calculations support the algebra but do not establish physical applicability.

Structural reconciliation retains all 37 historical anchors with no missing/duplicate local labels or absent figures. The main PDF compiled in two final LaTeX passes (97 pages); the unchanged supplement is 15 pages. No searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings appeared. The broader manuscript merit audit remains unfinished.
