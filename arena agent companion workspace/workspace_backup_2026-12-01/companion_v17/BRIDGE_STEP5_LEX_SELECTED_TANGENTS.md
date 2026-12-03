# Bridge step 5 — Generic selection and LP tangent maps

## Why this step
The previous steps isolated a potential flat L1-optimal face in M4a and showed that a solver's returned point does not establish output uniqueness. This step develops a mathematically defined *alternative selection rule* that can supply the required tangent maps even when the original primary LP has multiple optimal fluxes. It does not replace the archived experiment's rule or certify its numerical result.

## Theorem integrated
`thm:uniform-lex-lp-selector` considers a fixed full-row-rank standard-form matrix A, primary objective c, and output map L. For every nonempty bounded feasible polytope P(b)={w≥0:Aw=b}, minimize cᵀw, then minimize θᵀLw on its primary-optimal face. Outside a finite union of proper hyperplanes in output-weight space, **one fixed θ gives a unique selected output simultaneously for every such right-hand side b**. The primary optimal output and auxiliary optimizer need not be unique.

The proof uses the finite set of circuit directions of the fixed A. Avoiding orthogonality to every circuit with nonzero output ensures that no edge of a secondary-optimal face changes the output; connectedness of its vertex-edge graph then gives output uniqueness. These exceptional hyperplanes depend on A and L, not on b.

For each fixed θ, a single sufficiently small η>0, dependent only on A, c, L and θ, makes the minimizers of (c+ηLᵀθ)ᵀw exactly the lexicographic minimizers simultaneously for all eligible b. The proof chooses η using the finite collection of basis reduced costs and verifies both inclusions using reduced-cost identities. This is an existence result; no numerical bound η or exceptional-set certificate has been computed for the metabolic model. An arbitrary large scalar weight can change the primary optimum.

`cor:lex-selected-lp-tangent` applies this construction to finitely many adjustment families and the step 2 tangent theorem: a common generic θ and sufficiently small scalar weight provide unique selected outputs and locally uniform piecewise-affine tangent maps, provided the stated baseline, boundedness, affine-RHS and compact-neighborhood feasibility assumptions hold. The sequential tangent-commutator result then applies. This closes the selection/uniqueness part *conditionally for the constructed rule*; it does not discharge actual-model feasibility or common-baseline hypotheses.

## Noncanonicity and numerical sanity checks
For the explicit reverse-column toy model x=y≥0 with anchor (ε,0), every (t,t), 0≤t≤ε, minimizes |x−ε|+|y|. Secondary weights (1,2) select (0,0), while (−1,−2) select (ε,ε), giving distinct normalized outputs (0,0) and (1,1). Thus selection changes the tangent and cannot be treated as a purely technical or canonical choice.

`checks/lexicographic_moma_selection.py` verifies exact-primary-then-secondary optimization and a small scalarization for four ε values in this toy example. It also verifies a large scalar weight that changes the primary optimum. The checks are numerical illustrations, not proof of the general theorem or application to iML1515. `bridge_lex_selection_checks.txt` also records the earlier generic square check and the reconciliation anchor/figure checks.

## Application boundary
The pinned M4a `solve_moma` minimizes unweighted L1 deviation and has no secondary flux objective. The engine's separately generated seeded weights pertain to other optimization stages, not the MOMA objective. Therefore the new selector is a proposed model refinement, not a reconstruction of the historical solver-selected fluxes; the archive mismatch and exact optimality/uniqueness question remain unresolved. A selected mathematical connection does not establish physical transport. Actual applicability would require a fixed-matrix bounded standard-form representation, local feasibility and a common baseline, and a documented secondary rule; any computed η would need suitable exact or validated bounds.

The full pdflatex/BibTeX/pdflatex×2 build passed, 93 pages, with no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. Final source SHA-256 `1e21b64c708553f5bdf03dcb9198abffdbc92aed3399d8afefcdfcc1f0f96fdd`. The new theorem merits independent mathematical review.
