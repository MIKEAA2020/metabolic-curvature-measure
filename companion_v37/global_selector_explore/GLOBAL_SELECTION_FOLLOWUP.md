# Global first-stage selection: stronger relaxation and exact competitor repairs

## Outcome

The full first-stage selection problem remains **unresolved**. We did not obtain a certified global sign, nor a sign-changing counterexample. We did construct a more targeted LP outer-relaxation hierarchy, test it on the zwf–gnd ε=1/8 case, and supply 16 exact feasible joint-competitor repairs for use in a future rigorous computation.

The numerical outer upper bound for forward-minus-reverse biomass decreased as follows:

| Exploratory relaxation | Numerical upper bound |
|---|---:|
| Budget-aware, coarse coordinate intervals, one competitor | +2.87616 |
| 1,001 forward and 990 reverse screened coordinate intervals, one competitor | +0.00108918 |
| Same screening, two numerical competitors | +0.00065184 |
| Eight numerical competitors, tighter numerical FVA padding | +0.00047078 |
| Nine separately checked exact competitors, same numerical FVA padding | **+0.00047752** |

All remain positive, hence even their numerical relaxations do **not** settle the sign. Comparisons between rows involve slightly different numerical padding and competitors; they demonstrate where tightening matters, not a rigorous monotonic numerical error bound. Most importantly, the coordinate FVA results and outer LP optima were computed in floating point and are not independently dual-certified. Padding by 10⁻⁸ or 10⁻⁷ does not by itself make them rigorous. A positive upper bound is not a witness that a positive order effect is attainable.

## Exact mathematical construction behind the experiment

Let X be the first-stage polyhedron, a the fixed starting point, and U₁ the objective of a known feasible first-stage point. Any δ₁-near-optimal first choice x satisfies `||x−a||₁ ≤ U₁+δ₁`. Introduce t with `tⱼ ≥ |xⱼ−aⱼ|` and `Σtⱼ≤U₁+δ₁`. Suppose valid coordinate bounds `Lⱼ≤xⱼ≤Hⱼ` are available. For every exact feasible joint-stage competitor yᵏ, the secant φⱼᵏ of `|xⱼ−yᵏⱼ|` over `[Lⱼ,Hⱼ]` is an affine upper bound on that absolute value. The triangle inequality also gives `|xⱼ−yᵏⱼ|≤tⱼ+|aⱼ−yᵏⱼ|`.

Introduce zⱼᵏ≥0 with `zⱼᵏ≤φⱼᵏ(xⱼ)` and `zⱼᵏ≤tⱼ+|aⱼ−yᵏⱼ|`, and s≥0 with `s≤Σⱼzⱼᵏ` for each k. Every genuine x is represented by choosing `t=|x−a|`, `zᵏ=|x−yᵏ|` and `s=minₖ||x−yᵏ||₁`. Therefore its exact joint optimum distance is at most s. For a δ₂-near-optimal joint output y and any ρ≥0, `|hⱼ|≤ρ`, arbitrary λ, and readout c, the box-dual inequality from v36 yields

`cᵀy ≤ ρ(s+δ₂) + hᵀx + Σⱼ max(pⱼl₂ⱼ,pⱼu₂ⱼ)`, where `p=c−h+Sᵀλ`.

Maximizing the right-hand side over this linear relaxation gives a valid upper bound **if** all interval bounds and competitors are valid and the LP upper bound is certified. Adding another valid competitor adds a constraint and cannot loosen the exact relaxation. This is a constructive formulation; it does not assert tractability or prove the present numerical output.

## Exact competitor repair

For the ε=1/8 zwf–gnd case, 16 numerical joint-stage competitor vectors produced during exchange were replaced by rational vectors. `verify_repaired_competitors.py` independently checks all 1,919 stoichiometric equations and every joint reaction bound, using the v35 AST/Fraction verifier. Each replacement lies within 4×10⁻⁵ L1 of its archived binary64 candidate; the maximum checked distance is approximately 2.99739×10⁻⁵. This establishes competitor feasibility, **not** LP optimality or validity of numerical FVA intervals. The nine-competitor row uses the existing exact repaired joint state plus eight independently checked rational competitors for each direction. The extra ninth candidate in the stored 16 serves potential subsequent iterations.

## What remains before a global claim

1. Construct exact rational dual bounds for the screened first-stage coordinate intervals—or a smaller subset sufficient for a sign certificate. There were 1,001 forward and 990 reverse numerically screened coordinates, with two LP solves each. Some coordinates may be eliminated or grouped, but numerical min/max values alone do not bound their exact extrema.
2. Build the outer LP from those certified intervals and exact competitors, then certify its optimum with rational dual bounds. If its upper bound remains positive, improve the relaxation, branch on unresolved signs, or find a genuine certified counterexample; do not infer a sign.
3. Only after a reference order-sign result is certified should it be propagated to tracking over all first-stage selections. Biological validation remains separate.

## Reproduction and provenance

The exploratory FVA script uses `highspy` 1.16.1 with a reused simplex basis; the other solvers use SciPy/HiGHS. `fva_tighten_experiment.py`, `fva_global_bound.py`, `exchange_competitor_bounds.py`, `rational_competitor_relaxation.py`, their numerical outputs and NPZ candidate files are in this directory. `repair_competitors.py` builds rational replacements; run `python3 global_selector_explore/verify_repaired_competitors.py` from the manuscript root to verify them. The base model, exact input semantics, selected-path certificates and v37 manuscript are unchanged.

This is a follow-up evidence package, not a new manuscript theorem or a submission-ready scientific validation. The previous v37 local-neighborhood theorem remains the strongest exact selection-robust sign claim.
