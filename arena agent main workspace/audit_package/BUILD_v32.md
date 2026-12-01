# v32 localized reconstruction theorem

v32 is a checkpoint based on v31; v31 remains unchanged.

## Formalized refinement reconstruction

The reconstruction used by the BT-6 experiment is now stated explicitly. For each facet $F$, its integrated Hessian mass $A_F=[\nabla\Phi_h]_F\otimes n_F\,|F|$ is assigned to one nearby grid cell: diagonal facets to their quadrilateral cell, vertical facets to the cell on the left, and horizontal facets to the cell below. The cell density is the sum of assigned facet masses divided by cell area.

A new proposition proves that any such localized cell redistribution of a matrix-valued Radon measure, on cells of diameter $O(h)$, differs from the original measure by at most $C h\,\mathrm{Lip}(\psi)\,\|\mu_h\|_{TV}$ against Lipschitz tests. It also proves total-variation contraction and mass preservation. Thus, under the local TV bound supplied for concave LP value Hessians by v31, the reconstructed measures converge weakly to the smooth Hessian when the cell size tends to zero; discrete duality is not needed for this weak measure claim.

The stronger $L^1$ density claim is kept distinct. The reported aligned reconstruction errors are 0.131 at n=16 and 0.0084 at n=256 (fitted rate 0.99). On the 0.22h-jittered mesh, the naive patch has errors 0.344 to 0.291 (fitted rate 0.059 over the tested range). This finite range supports persistent bias but is not an asymptotic counterexample; a general-mesh strong-$L^1$ result still requires the corrected dual-diamond construction. The script's weak-pairing data are explicitly identified as measuring the raw facet measure, not the reconstructed density.

## Build

Three-pass pdfLaTeX build completed using the established microtype workaround. PDF: `v32_build/journal_manuscript_v32_local_reconstruction.pdf` (41 pages). Final pass has no warnings, unresolved references/citations, or over/underfull boxes. SHA-256 values are in `v32_audit_manifest.sha256`.
