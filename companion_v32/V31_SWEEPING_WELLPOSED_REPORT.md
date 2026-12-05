# V31: well-posedness of the constrained tracking bridge

## Mathematical result

For nonempty polyhedra C(t)={z:Az≤b(t)} with fixed A and Lipschitz b(t), a classical Hoffman error bound yields a uniform Hausdorff-Lipschitz estimate for the sets. A standard convex perturbed sweeping-process theorem then gives existence for x' ∈ -k(x-r)-N_C(t)(x), provided the reference r is Lipschitz; normal-cone monotonicity gives uniqueness. This is an application of established theorems, not a newly claimed foundational sweeping theorem. No Slater point or stable active set is required.

For an exactly feasible sequence of stoichiometric endpoints, interpolation of states and lower/upper bounds with the same smoothstep weight witnesses nonempty feasible sets throughout the path. Thus the v30 tracking and transfer bounds hold for a unique constrained trajectory in this exact mathematical class. The manuscript gives explicit inequalities for propagating endpoint repair radii into reference deviations, margins, stage speeds and endpoint differences.

Important limitation: the stored iML endpoints have nonzero numerical residuals and have not been proven exactly feasible. We have not computed a usable certified Hoffman constant or supplied exact rational feasible replacements, so the theorem is not yet an exact numerical certificate for those files. Repair need not preserve their original optimizer status. The constrained law remains an idealized controller, not observed biological kinetics.

Sources: Arroud and Colombo, arXiv:1610.09301, for the standard perturbed sweeping framework; Peña, Vera and Zuluaga, arXiv:1905.02894, for Hoffman constants and error bounds. Both are now in the manuscript bibliography.

## Numerical investigation

Implemented projected Euler/catching-up steps for the forward .125 paths for both pairs, K=3, with 10, 20 and 40 steps per stage. Floating-point OSQP projections have maximum box residual 1.43e-6 and mass residual 6.87e-8 across these tests; one subproblem returned `solved inaccurate`. The final biomasses were nonmonotone across refinement: 0.80216, 0.80132, 0.80002 (sdhD–nuoG); 0.87114, 0.87010, 0.87136 (zwf–gnd). This is not a convergence certificate, does not reliably estimate the continuous-time output, and does not compare reverse orders. Retain this negative/ambiguous result rather than presenting it as validation.

Separately, on the analytically solvable one-dimensional moving-cap example, projection Euler had maximum grid errors 0.013606 at 10 steps and 0.0003852 at 320 steps, with zero sampled cap violation. This is a sanity check for that scalar problem only.

## Files

- `sweeping_wellposed_bridge.tex`: existence/uniqueness proposition, proof, stoichiometric corollary, repair inequalities and diagnostic.
- `metabolic_loop/sweep_catching_up.py`, `_results.json`, `_output.txt`: numerical test and honest solver statuses.
- `metabolic_loop/sweep_toy_convergence.py`, `_results.json`, `_output.txt`: scalar check.
- `companion_categorical_v31.pdf` / `.tex`: integrated manuscript.

Next: exact or certified endpoint repair, a quantified error bound or certified witness, and convergence-controlled constrained simulations including both directions. No experimental or causal biological validation has been performed.
