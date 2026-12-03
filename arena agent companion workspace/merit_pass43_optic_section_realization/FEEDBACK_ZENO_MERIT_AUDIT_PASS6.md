# Feedback–Zeno merit examination — pass 6

## Decision and reconciliation

The earlier POVM/decoder construction was a deliberately chosen realization, not evidence that the seven-domain semantic predictor is physically realized. But the limit argument does not depend on the POVM representation. Simply moving the complete result to the supplement would discard a genuine general dependency; leaving the selected construction as the central theorem would exaggerate its domain-specific relevance. The revised main theorem retains and strengthens the actual analytical result, while placing the selected constructions and numerical example in the illustrative supplement.

## What changed

- Generalized the feedback target to **any** trace-distance Lipschitz self-map of the projected density matrices with constant a < 1. The proof uses only this bound. The family may be nonlinear and need not have a POVM/decoder representation.
- Retained the finite-dimensional projected-unitary postselection, small-step contraction, uniform finite-time limit, exponentially contracting flow, unique stationary state, O(tau) fixed-point approximation, and all-success probability bound. This is a conditional mathematical bridge, not an optic–quantum identification.
- Moved the selected nonlinear POVM/decoder construction, its proof that it meets the hypothesis, the chosen nonconstant postselection example, and the three-level numerical illustration to the supplement. The original physical and semantic limitations remain explicit in the main text.
- Corrected the generalized theorem's stationary-state conclusion: it asserts the generator balance, not probabilities that need not exist for an arbitrary target.

## Verification and limitations

The bound on the feedback map follows by convexity: Lip(B_tau) <= a+(1-a)exp(-lambda tau). Projected-unitary leakage is O(tau^2), so it cannot defeat the O(tau) contraction for sufficiently small steps. The uniform one-step O(tau^2) expansion and Lipschitz vector field yield finite-time Euler convergence; contraction gives uniqueness and the stationary-state O(tau) estimate. These arguments establish the theorem under its explicit assumptions, not their applicability to the semantic predictor. A state-dependent rule generally requires a separately specified information and control mechanism, not an operation on a single unknown state without disturbance.

Re-ran the existing three-level numerical script; the results are saved in `feedback_zeno_numerical_check.txt`. They reproduce the stated discrepancy and survival values but test only that selected model. Both PDFs compiled successfully: main 90 pages, supplement 15 pages. The final logs contain no matches for undefined references/citations, multiply defined labels, overfull boxes or oversized floats. This is a targeted pass, not a completed merit audit of the entire manuscript.

## Remaining work

Construct or rule out a faithful realization/intertwiner relating the intended optic update to a justified physical or operational feedback model; establish its hypotheses rather than importing them from the chosen example. Further supplement examination and the broader manuscript merit audit remain unfinished.
