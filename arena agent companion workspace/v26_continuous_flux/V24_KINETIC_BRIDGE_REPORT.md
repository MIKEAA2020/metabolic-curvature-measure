# v24 — constructive kinetic bridge and orientation test

## What is new

This version continues from the preserved v23 checkpoint. Its new `sec:kinetic-transport-realization` turns the selected Fisher transport into an explicit controlled dynamical realization rather than merely asserting an abstract readout.

1. **Positive exchange realization.** `thm:kinetic-simplex-lift-v24` constructs all n(n−1) conversions X_j→X_i with nonnegative state- and control-dependent per-capita rates `q_ij=M p_i+v_i`. On a compact interior neighborhood, M can be chosen so these are nonnegative, and direct calculation proves that their mass-conserving ODE equals an arbitrary declared smooth simplex-tangent selected velocity v, linear in intervention velocity. At zero intervention speed all pairwise fluxes are positive and balanced. This is an exact model-to-model bridge, not merely a diagram.
2. **Specific nonzero, safe loop.** `con:kinetic-fisher-loop-v24` instantiates the three-state Fisher example with six conversions, a pool readout and safety threshold 1/20. At the specified initial state the signed leading coefficient is 104/225, and its fractional-margin coefficient is 416/45. It gives a pathwise safety estimate, not only an endpoint inequality.
3. **Memoryless-selector obstruction.** `prop:memoryless-selector-v24` proves that a single-valued base-only selector, including a unique static optimizer, returns to the same state after any based loop. A nonzero loop response therefore needs a stateful selected transport, changing reference, hysteresis or another explicitly modeled memory mechanism. This connects the positive construction to the solver-selection issues raised by the audits without identifying archived MOMA scores with holonomy.
4. **Controlled orientation estimator.** `prop:orientation-estimator-v24` derives a quantitative error bound: common orientation-even drift cancels; residuals must be o(area) for infinitesimal identification; an uncontrolled area-order odd nuisance remains confounded. It links to the v23 comparison bound.
5. **Non-decorative model figure.** `kinetic_fisher_loop_v24.png` shows convergence of forward, reverse and paired normalized responses and sampled minimum safety margin in the selected controlled system. It is explicitly labeled a model calculation, not biological data; the analytical safety bound is separate.

## Verification

`check_kinetic_realization.py` independently constructs the rates and integrates the actual six-conversion ODE. Across 1,000 sampled interior states/controls, maximum difference between the kinetic vector field and the selected lift was 5.33e−15, with minimum sampled conversion rate 4.405. At zero control the net velocity was zero while minimum directed exchange flux was 1.25 in the chosen example. Forward/reverse closed loops with side lengths 0.04 to 0.002 have positive sampled rates, positive sampled safety margins, and a paired coefficient approaching 104/225; the smallest-loop estimate is 0.46069 versus 0.46222. Total-mass errors stayed below 7e−16. Full output is `check_kinetic_realization_output.txt`; plotting code/output are included.

Final v24 PDF built successfully on repeated pdflatex passes: 135 pages, no reported undefined references/citations, duplicate labels or overfull warnings. A source scan found 412 labels, no duplicates and no missing standard references. Numerical sampling supports the exact algebra but does not prove safety between sampled points; the paper's pathwise bound addresses the latter under its stated hypotheses.

## Boundaries and next steps

The exchange network is an engineered, state-feedback-dependent controlled model. It is not a measured metabolic network, fixed-rate enzyme model, thermodynamic turnover model, RAF regeneration proof, or biological validation. The positive pairwise exchange has zero net current at zero control. Mapping this construction to an independently measured biochemical system would require observed dynamics, admissible controls, a justified readout and controlled confounders. Many higher-categorical and supplement claims still need proportionate independent verification.

`companion_categorical_v24.tex` and `.pdf` contain the manuscript. The v23 source and PDF remain in `/home/user/companion_v23`, and the previous v21/v22 versions are unchanged.
