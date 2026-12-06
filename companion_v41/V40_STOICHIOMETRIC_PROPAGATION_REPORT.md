# V40: exact stoichiometric propagation and a stronger global bound

## Result and scope

For zwf–gnd at ε=1/8, over exactly the same declared first-stage objective sublevels and all 10⁻⁵-near-optimal joint selections as v38/v39, the independently verified rational bound is

**forward biomass − reverse biomass ≤ 362419216553/200000000000000 = +0.001812096082765 < +0.002.**

The previous exact upper bound was +0.020309395927406. The new bound is more than elevenfold smaller, but remains positive: it proves neither a global negative sign nor an attainable positive difference. The local negative sign result, other pairs/depths, and physiological caveats are unchanged.

## Structural improvement

Rather than certify thousands of additional coordinate extrema by independent LPs, use each exact stoichiometric row `Σ cᵢxᵢ=0`. If the current certified box gives bounds Lᵢ≤xᵢ≤Hᵢ, then for each cⱼ≠0, enclose `−Σᵢ≠ⱼ cᵢxᵢ/cⱼ` using those intervals. Intersect with the old bound and round outward. Every update contains every feasible point in the preceding box; induction proves any finite sequence valid. This general observation does not require convergence to a fixed point or assert that interval propagation yields exact extrema.

Starting from the prior certified 321 coordinate/order intervals and the exact first-stage dual-gap box, outward-rounded to a 10⁻⁸ grid, propagation tightened at least one endpoint of 2,015 forward and 2,007 reverse coordinates. These counts are relative to the rounded initial boxes; they do not represent new biological data or independently optimized extrema. Two exact replay passes checked **4,101 forward and 4,063 reverse row deductions** individually using an independent checker. Forward and reverse runs terminated after 21 and 14 passes respectively, each with a final zero-update pass.

The new bounded outer LP uses these derived boxes, the same nine exact feasible joint competitors per order, and the v38 exact readout duals. Floating-point dual suggestions are converted to exact rationals, clipped where necessary, and their coefficient residuals are bounded over the finite variable box. The certified component bounds are 34888309929003/40000000000000 and −87039565214231/100000000000000. Adding them gives the displayed fraction.

## Verification

Run from the v40 root:

```
python3 global_selector_explore/stoichiometric_propagation/verify_propagated_global_bound.py
```

The top-level checker first invokes the independent trace replayer, which reruns the coordinate certificates and verifies each row implication. It then checks the exact base/competitor certificates, reconstructs the propagated boxes and secant/LP coefficients from rational inputs, and verifies the final residual bound. Its expected output explicitly says `Not a sign proof.` Tested with Python 3.13.18 and NumPy 2.3.5; SciPy/HiGHS are needed for *candidate generation* but not the exact verification path. Detailed data, code, trace, and outputs are in `global_selector_explore/stoichiometric_propagation/`.

## Numerical pilot and caveats

A first floating-point propagation pilot with a 10⁻⁹ padding reported solver infeasibility despite the known exact repaired anchors lying inside the propagated coordinate intervals. A repeat with looser padding and presolve disabled solved successfully. This is a numerical stability warning, not a proof of model infeasibility. The result above does not rely on either floating-point propagation or solver infeasibility; its exact trace and finite-box residual certificate are checked independently.

The v40 manuscript adds the general row-propagation lemma and the computational result, preserves the self-contained v39 abstract, and maintains the distinction between model-specific exact calculations, unproved global sign robustness, and biological interpretation. No convergence-controlled new physiological simulation or external biological validation was performed.
