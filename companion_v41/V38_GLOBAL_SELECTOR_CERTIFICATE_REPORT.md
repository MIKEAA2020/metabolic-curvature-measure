# V38: exact global upper bound over near-optimal selector sublevels

## Main result

For zwf–gnd at ε=1/8, with the exact v36/v37 model and intervention semantics, every pair of forward/reverse first-stage selections in the specified sublevels `||x−a||₁ ≤ U₁+10⁻⁵`, followed by any exactly feasible joint selections within 10⁻⁵ of their respective joint optima, satisfies

**forward biomass − reverse biomass ≤ 10154697963703 / 500000000000000 ≈ +0.020309395927406 < 0.021.**

Here U₁ is the exact first-stage objective of the repaired feasible point for that order. Consequently the sublevel includes all 10⁻⁵-near-optimal first-stage choices. It may also contain other feasible choices. The upper bound is positive: **it does not prove the global sign and is not a sign-changing counterexample**. V37's negative local-anchor theorem remains unchanged.

The exact component bounds are 438016292612009/500000000000000 for forward biomass and −213930797324153/250000000000000 for negative reverse biomass. They are separately valid over all choices in the stated respective classes.

## How the certificate works

The outer relaxation uses the first-stage objective budget, 321 independently certified coordinate/order intervals, nine verified exact joint-stage competitors per order, secant bounds for distance to competitors, and existing exact joint-box readout duals. Every genuine sequential choice is represented in the relaxation; this is proved in `global_outer_certificate_bridge.tex`.

Numerical LPs supply candidate inequality and equality multipliers only. The verifier interprets these as exact binary rationals, clips inequality multipliers to be nonnegative, reconstructs all coefficients independently, and adds a rigorous finite-variable-box upper bound on the residual `c−Aᵀλ−Eᵀν`. This makes dual stationarity unnecessary. Coordinate endpoints are conservatively rounded outward on a 10⁻¹⁰ grid; each rational summand is rounded upward on a 10⁻¹⁵ grid. The output is a rigorously conservative rational number, not a floating-point optimum or merely solver status.

## Reproduction

From the v38 directory run:

```
python3 global_selector_explore/verify_global_outer_bound.py
```

This invokes the independent AST/Fraction base certificate checker, all five coordinate-certificate verifiers and the exact competitor verifier before reconstructing the outer bound. No optimization solver or highspy is needed to verify the certificate. Numerical candidate generation is separately supplied and depends on SciPy/HiGHS and the included FVA data; its output alone proves nothing.

The v38 manuscript integrates the result, an abstract competitor–secant lemma, and proof in a new section, with introduction, roadmap, conclusion, future-work and data-availability updates. It retains the full v37 scope and limitations. No new biological experiment or convergence-controlled trajectory simulation was performed. The manuscript compiled to 158 pages, and its final LaTeX pass reported no undefined references or overfull boxes. A structural audit reported no missing references.

## Open

Closing the remaining positive gap requires improved outer relaxation, certifiable branching, or a rigorously feasible sign-changing example. The result is specific to one pair/depth and specified near-optimality, not a universal biological claim or proof of physiological kinetics.
