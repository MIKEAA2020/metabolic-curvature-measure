# Internal bridge step 5 — symmetry, optimization selection, and order mismatch

## Motivation and interface
The manuscript's LP tangent bridge requires a declared selection when primary optima are nonunique. Its symmetry/Noether discussion separately requires verified invariance. This step connects them by showing how a finite symmetry of a *whole family* of convex adjustment problems can be respected by a selected optimizer and can constrain a concrete sequential observable. It does not assume that the historical M4a model has the required symmetry.

## Main mathematical results
`thm:symmetric-adjustment-selection` considers a finite group acting linearly on states and on intervention labels. Assuming convex feasible sets, convex objectives with attained minima, and covariance of the complete optimization problems, it constructs equivariant primary-optimal selectors. For an orbit representative k, it averages transformed selected optima over the label stabilizer:

    T̄_k(a) = (1/|G_k|) Σ_{h∈G_k} h⁻¹ T_k(h a).

Every summand is an optimum at (k,a), and the optimal set is convex, so the average remains optimal. Extending by conjugation to the label orbit gives T̄_{gk}(ga)=gT̄_k(a). If the baseline is fixed and the original selectors have locally uniform continuous tangent maps, finite averaging preserves those limits. The theorem does not say primary optima become unique and the symmetrized selector can still depend on the original choices. The earlier LP theorem supplies one possible source of selectors and tangents under its own additional hypotheses.

`prop:symmetry-order-mismatch` proves a testable consequence: if an element g exchanges the two intervention labels, fixes the combined label and the baseline, then for the two selected sequential endpoints,

    g Δ_ε = −Δ_ε.

Every g-invariant linear observable therefore has zero order mismatch, exactly for each ε; the tangent limit obeys the same relation when it exists. The full vector mismatch need not be zero.

`prop:symmetric-l1-mismatch` demonstrates this using two nonnegative L1 adjustments with single constraints 2x₁+x₂≥2ε and x₁+2x₂≥2ε, and their intersection for the combined update. Their sequential mismatch is (ε/2,−ε/2): its sum vanishes but its L1 norm is ε. All relevant optima are proved unique analytically. A separate simplex example shows why demanding a symmetry-invariant linear tie-break is insufficient: invariant weights can be constant on a nontrivial primary-optimal face, while averaging a selected optimum with its group images gives an equivariant primary optimum.

## Scope and interpretation
The group must preserve the relevant feasible sets and objective, transform intervention labels as stated, and fix the baseline. Applying the result to M4a would require checking stoichiometry, bounds, reference flux, knockout definitions, objective, and the actual selection rule; none of those symmetry hypotheses is asserted for an archived pair. A norm can remain order-sensitive even when an invariant *linear* readout is not.

The manuscript's Noether section now cross-references the connection while explicitly distinguishing finite-group equivariance from a continuous variational symmetry, conserved momentum, or gauge covariance of a separately specified connection. No empirical conservation law or physical connection has been established.

## Checks and build
`checks/symmetry_selected_adjustments.py` solves the symmetric two-constraint L1 problem for four ε values, checks anti-invariance and the invariant sum, and checks a degenerate-face selector and symmetrization. It additionally tests S₃ averaging, equivariance and the exact rescaled tangent on a simple family of convex optimization problems. `checks/lexicographic_moma_selection.py` and the reconciliation anchor/figure checks were rerun; output is in `bridge_symmetry_selection_checks.txt`. These are finite numerical illustrations, not proofs of the general theorem or validation of biological symmetry.

The first build exposed an overfull inline formula; it was reflowed. Final pdflatex → BibTeX → pdflatex ×2 succeeded, 99 pages, with no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. Source SHA-256 `5088ef5ce262aab25151190d71ffdd1132d29d9df54625a059e8bc7a53e679eb`; PDF SHA-256 `2c9bf70a3a1e9fb0f56eafce5c150dc617541b1e930bc66e399104af40f2985e`. Independent mathematical review remains appropriate.
