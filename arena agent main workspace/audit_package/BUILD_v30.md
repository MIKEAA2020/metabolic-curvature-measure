# v30 quantitative refinement–resolution bridge

v30 is a separate draft based on v29; v29 and all earlier sources remain unchanged. This pass addresses the proof-to-claim gap in Theorem B(v) identified during the steelmanned audit review.

## Mathematical change

The resolution-window statement now includes an explicit interior error estimate. For a shape-regular P1 interpolant of `u in C^3(Omega)`, a compact interior set `K`, and a compactly supported unit-mass mollifier `phi_sigma`, the proof gives

`||mu_h * phi_sigma - D^2 u||_{L1(K)} <= C |K| [ h^2 sigma^{-2} ||D^2u||_infty + sigma ||D^3u||_infty ]`.

The first term follows from the P1 interpolation bound and `||D^2 phi_sigma||_1 = sigma^-2 ||D^2 phi||_1`; the second is the first-moment mollification estimate. Thus any joint sequence with `sigma -> 0` and `h/sigma -> 0` converges in `L1(K)`. Where both derivative norms are nonzero, the relative bound is expressed using `L_var = ||D^2u||_infty / ||D^3u||_infty`. The theorem also specifies the interior-support condition and preserves the distinct fixed-mesh limit: as `sigma -> 0`, mollifications converge weakly to the facet measure `mu_h`, not the smooth density.

## Build and checks

Built with three pdfLaTeX passes using the established microtype workaround. PDF: `v30_build/journal_manuscript_v30_quantitative_bridge.pdf` (40 pages). Final pass reported no unresolved-reference/citation, overfull-box, or underfull-box warnings. Source and PDF SHA-256 values are recorded in `v30_audit_manifest.sha256`.
