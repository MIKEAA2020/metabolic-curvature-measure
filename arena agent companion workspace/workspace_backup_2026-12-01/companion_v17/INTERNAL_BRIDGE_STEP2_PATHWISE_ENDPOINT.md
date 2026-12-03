# Internal bridge step 2 — finite-envelope pathwise and endpoint control

## Shared objects and assumptions
This step combines `thm:envelope-margin-bridge`, `prop:envelope-switch-loop`, the small-loop holonomy theorem, and the separate horizontal pathwise bound. All statements concern the same finite family of C² branches r_j, envelope E=max_j r_j, constructed margins h_j=b−r_j and h=b−E, and the same lifted coordinate square. Initial h₀>0. The lift uses a specified smooth connection independent of auxiliary state z; z is an independently specified absolutely continuous path. Uniform horizontal and auxiliary derivative bounds must hold on the declared neighborhood, and the segment between the initial and final z values must lie in that neighborhood. These are substantive hypotheses, not consequences of curvature.

## Main result
The new `thm:envelope-pathwise-endpoint` states that if |H_i r_j|≤M_j for the two lifted coordinate directions, ‖D_z r_j‖_*≤L_j, and V_z is the total variation of z along the loop, then

    h(t) ≥ min_j {h_j,0 − 4 ε M_j − L_j V_z}.

This holds at every point, including through branch switches, because it bounds each branch separately before taking the minimum. Strict positivity of the right side is a concrete sufficient pathwise certificate. If V_z≤V̄ is known, it yields the explicit constraints 4εM_j<h_j,0−L_jV̄ for every j, subject also to the neighborhood restrictions; M_j=0 branches require a strictly positive right-hand side.

With unit coordinate bivector and the prior small-loop hypotheses, the same result gives the distinct endpoint estimate

    [h₀−h_end]⁺/h₀ ≤ ε² κ_A(x₀) + (C ε³ + L_max ‖z_end−z₀‖)/h₀,
    κ_A(x₀) = V_max K_E(x₀)/h₀.

Here κ_A uses branches active at the starting point, while the pathwise certificate accounts for **every** branch. C is an available local remainder bound, not a computed constant. The proof separates fixed-z curvature transport from the independently bounded auxiliary endpoint difference. Once the pathwise bound is positive, endpoint positivity already follows; the endpoint estimate adds a quantitative loss bound, not another necessary safety condition.

## Counterexample: why the interface needs all branches
For the flat connection dp=dθ₁, let r₁=0, r₂=p−0.05, b=0.1, and use a square of side 0.2 starting from p=0. Initially r₁ is uniquely active and constant. At the end of the first edge p=0.2, r₂ dominates and h=−0.05; at the loop endpoint p=0 and h=0.1. Thus an initial-active-only path bound, curvature zero, and a safe endpoint all miss the intermediate failure. The all-branch estimate remains a valid (conservative) lower bound.

## Tests and evidence status
`checks/envelope_pathwise_bridge.py` exercises (1) a curved connection dp=dx+2x dy with tied branches E=|p|, (2) the flat inactive-switch counterexample, and (3) a varying auxiliary state with a total-variation bound. In example (1), ε=.05 and b=.5 give actual minimum h=.445, certified lower bound .3, and endpoint relative loss .01 matching the curvature bound .01. In the auxiliary example the bound is .03 and the observed endpoint loss is .03. These are constructed numerical sanity checks, not biological validation or proofs of the general theorem.

The regression file `bridge_envelope_pathwise_checks.txt` also includes the prior envelope check, flat-connection/pathwise audit, and reconciliation anchor/figure checks. The future-directions entry now records the finite-envelope combined certificate while leaving a curvature-only pathwise invariant open. Nothing identifies the constructed budget margin with physical viability, and no Nagumo or kernel equivalence is asserted.

Full pdflatex → BibTeX → pdflatex ×2 completed successfully: 95 pages, with no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. Source SHA-256 `720bb8bdb98de85fd95a240d695cdebbec4a923e590e6740ade12435d0629aa3`; PDF SHA-256 `bd6c0c7f34ca45b4e7caf611145d11524a73df2cda588910b0669b1866a91925`. New mathematics remains suitable for independent review.
