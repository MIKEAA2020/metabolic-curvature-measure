# v37 proof-completeness audit

**Scope:** presentation/completeness of manuscript-specific mathematical proofs in `journal_manuscript_v37_audit_implemented.tex`. This is not a fresh validation of all numerical analyses or a general mathematical referee report.

## Outcome

Every theorem, proposition, and corollary in the manuscript has a corresponding proof in the article or appendix. Proofs of established textbook/literature results are cited rather than reproduced. The two long arguments (the fixed lexicographic selector and reconstruction part (iv) of the refinement theorem) are complete proofs under dedicated headings in the technical-proof appendix; the main appendix's cross-references are not being used as substitutes for proofs.

## Coverage

| Result | Proof location / disposition |
|---|---|
| Exact path-event decomposition and sum-form finite-difference recovery (`prop:pathdecomp`) | Inline proof; now includes the chain-rule and algebraic split, continuity-implies-normal-Jacobian-jump argument, facet Hessian/contraction, and resolved-event mesh calculation. |
| Value-function properties (`prop:alex`) | Appendix proof; derives the pointed projected dual representation and the GPR scope cases; standard convex-analysis facts cited. |
| Two-layer Hessian structure (`prop:twolayer`) | Appendix proof of the facet distribution and Alexandrov atom support/volume. |
| Dual optimal-face identity (`prop:dualface`) | Appendix proof via the affine dual representation and subdifferential image. |
| Fixed lexicographic selector continuity/PWA (`prop:lexpwa`) | Full technical-appendix proof; Hoffman, Berge, and multiparametric-LP results cited for the established ingredients. |
| Residual-corrected value–flux coupling (`thm:coupling`) | Appendix proof by linearity of distributional differentiation and pathwise one-sided slopes. |
| Semiconvexity/signed Hessians (`prop:semiconvex`) | Appendix proof of the PWA convexity equivalence and signed-measure statement; numerical grid observation remains identified as numerical evidence. |
| Monge–Ampère determinant formula (`prop:maatom`) | Appendix proof from normal-fan area/simplex volume. |
| Refinement–resolution bridge (`thm:Bprime`) | Appendix proves parts (i), (ii), (iii), and (v); the complete separate proof for (iv) is in the technical-proof appendix. |
| Sec law (`prop:seclaw`) | Appendix derives graph metric/curvature density and cites Cheeger–Müller–Schrader for the standard piecewise-flat curvature convergence theorem. |
| Local curvature-measure scaling (`prop:dichotomy`) | Appendix proof from volume and facet scaling. |
| Concave Hessian weak stability (`prop:concave-hessian-stability`) | Inline proof, including local variation bounds and extension from smooth to continuous tests. |
| Quantitative coarse-graining (`cor:value-hessian-coarse`) | Inline convolution/mollification estimate. |
| Localized cell reconstruction (`prop:localized-reconstruction`) | Inline test-function, variation, and mass-preservation argument. |
| Matched-smoothed reconstruction (`cor:smoothed-cell-reconstruction`) | Inline estimate and scale-limit argument. |

## Additional editorial/build checks

- Narrowed the value-function statement to **single-gene knockdown axes**, matching the domain actually covered by its proof.
- Removed a duplicated Berge (1963) bibliography item discovered during compilation.
- Source check: 15 theorem-like environments, 69 labels with no duplicate labels, 31 bibliography keys with no duplicate keys.
- Clean three-pass pdfLaTeX build completed using the project workaround `\\microtypesetup{expansion=false}` in a temporary build copy only. Final pass: no LaTeX warnings, unresolved citations/references, overfull/underfull boxes, or errors. The source manuscript itself does not contain the workaround.
- Built PDF: `journal_manuscript_v37_audit_implemented.pdf` (47 A4 pages).

## SHA-256

- `journal_manuscript_v37_audit_implemented.tex`: `92cca910350c0de74225de676fdbe4d1d380bd74d269c674943d2b53cbcbae3f`
- `journal_manuscript_v25_dam_refs.tex`: `250f4e0a757067e09a36e107a30a9fa9e0572ba11197d46f77464646332768d9`
- `journal_manuscript_v37_audit_implemented.pdf`: `f77b0ad086e882bd3243301b1870322d459c28e3d28b3e45e99532a7a86ab1e8`

No archival deposit or DOI is claimed. The proof audit does not change the previously stated readiness status of the reproducible package.
