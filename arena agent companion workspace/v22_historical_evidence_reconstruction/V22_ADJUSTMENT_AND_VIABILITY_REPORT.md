# v22: adjustment–holonomy and prospective viability pass

This pass adds a precise conditional bridge instead of equating all LP order effects with holonomy, and supplies the separately bounded auxiliary term needed for a prospective certificate. The earlier v22 checkpoint is preserved in repository commit `7f20c6bb97ffc8ad225c95bb300dc93de1816f56`. V21 is unchanged.

## 1. Smooth near-identity adjustments and loop transport

New Theorem `thm:smooth-adjustment-holonomy` considers two local diffeomorphic adjustment families with uniform second-order expansions and exact commuting translations of the base coordinates. The difference of the two forward orders is `ε²[X_i,X_j]+O(ε³)`. Composing the first order with the inverse of the second creates a closed comparison loop with the same leading bracket. If and only if the leading fields are identified with specified horizontal lifts, that vertical bracket is the corresponding curvature action under the declared sign convention.

The proof checks the cancellation of the separate second-order terms. It requires the maps' near-identity and local-invertibility hypotheses; the comparison inverse is mathematical, not necessarily a feasible reversal of a physical intervention. The previously established first-order mismatch after a common final LP adjustment remains a different observable. Neither the LP tangent theorem nor the deposited MOMA output has been shown to satisfy the new hypotheses. Thus this is a genuine conditional bridge, **not** a claim that the empirical score is holonomy.

The supplement gives a simple exact transport with vector fields `∂₁` and `∂₂+θ₁∂p`, bracket `∂p`, exact `ε²` open/closed differences, and a chosen linear margin. `check_adjustment_holonomy_and_assay.py` tests the example and random affine maps with nontrivial second-order terms; the observed cubic residual scaling supports the calculation but is not a general proof.

## 2. Prospective auxiliary-state certificate

New Corollary `cor:prospective-loop-certificate` combines the existing endpoint and pathwise estimates with an independently supplied bound `Var(z)≤W` and stated derivative/remainder constants. It yields distinct sufficient inequalities for positive endpoint and positive entire trajectory. The result is prospective only when those quantities are known independently and apply on the declared trajectory and the auxiliary interpolation segment; it does not derive the auxiliary dynamics from curvature or guarantee those assumptions in the application.

## 3. Intervention-test converse

The supplement now includes the two-component, mutually enabled stable repair ODE from the audit's counterexample. With threshold 0.95 and a 0.1 knockout, the target falls below threshold; restoring the original law returns the trajectory toward its stable equilibrium. An invariant box and contraction estimate justify recovery; the numerical check reproduces the illustrative values. This establishes a limitation of the stipulated endpoint test for the specified mathematical model, not biological autopoiesis or a universal replacement protocol. The main text points to this example alongside its existing false-pass example.

## Verification and remaining work

The manuscript (129 pages) and supplement (16 pages) were rebuilt; final logs show no undefined-reference/citation or overfull-box warnings, though hyperref bookmark warnings remain. Four v21 baseline hashes match. These additions are not full-manuscript proof certification, nor have novelty, journal suitability or the remaining empirical/semantic bridges been independently resolved. Continuing priorities include application-specific selectors and observables, archival prepatch records and downstream outputs, remaining figure and supplement review, and an independent technical and literature review.
