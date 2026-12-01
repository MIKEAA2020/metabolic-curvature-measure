# v33 smoothed reconstruction estimate

v33 is a substantial mathematical checkpoint based on v32; v32 remains unchanged.

## Added result

The v32 localized-cell theorem gives a flat/bounded-Lipschitz discrepancy of order `h` between the cellwise reconstruction and the exact facet measure. v33 adds the corresponding **strong-L1 statement after smoothing**. Translating a compact mollifier by at most `O(h)` changes it in L1 by at most `O(h/sigma)`, so for concave LP value functions `Phi_n -> f` locally uniformly, with `delta_n = ||Phi_n-f||_infty`, the manuscript now proves

`||mu_hat_n * phi_sigma - D^2 f||_L1(K) <= C [ (h_n/sigma) ||mu_n||_TV(U) + |K| delta_n/sigma^2 + |K| sigma ||D^3 f||_infty ]`.

Thus any intermediate scale with `sigma -> 0`, `h_n/sigma -> 0`, and `delta_n/sigma^2 -> 0` yields strong-L1 convergence of the **mollified reconstructed density**, on aligned or jittered meshes. This does not claim strong-L1 convergence of the raw cellwise density; the jittered finite-range results are kept separate and explicitly not treated as an asymptotic counterexample.

## Build

Three-pass pdfLaTeX build completed using the established microtype workaround. PDF: `v33_build/journal_manuscript_v33_smoothed_reconstruction.pdf`. Final pass has no warnings, unresolved references/citations, or over/underfull boxes. SHA-256 values are in `v33_audit_manifest.sha256`.
