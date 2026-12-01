# v31 value-measure stability extension

v31 is a separate draft based on v30. v29 and v30 remain unchanged.

## Mathematical change

The former broad LP-value-function bridge is split into two claims with different proof status:

1. **Proved ambient-measure theorem.** For finite concave value functions `Phi_n` converging locally uniformly on a common open convex domain to a finite concave `f`, their distributional Hessian measures converge locally weak-* to `D^2 f`; local total variation is uniformly bounded. The proof uses positivity of `-D^2 Phi_n`, a cutoff bound on its trace, and distributional convergence. It requires no triangulation, discrete-duality condition, or flux selector.
2. **Quantitative coarse-graining corollary.** On interior compact sets, if `f` is C3 and `delta_n = ||Phi_n-f||_infty`, then `||D^2 Phi_n * phi_sigma - D^2 f||_L1 <= C |K| (delta_n/sigma^2 + sigma ||D^3 f||_infty)`. This gives a concrete admissible smoothing-scale condition.
3. **Remaining conjecture narrowed.** The open issue is no longer convergence of the exact distributional Hessians. It is whether the particular sampled/reconstructed event measure `mu_hat_n` consistently approximates `D^2 Phi_n` under a structured discrete-duality or stable dual-diamond condition. The one-dimensional reproduction is described as finite-protocol evidence, not a proof of the multidimensional result.

## Build and checks

Three-pass pdfLaTeX build completed with the established microtype workaround. PDF: `v31_build/journal_manuscript_v31_value_measure_stability.pdf` (40 pages). Final pass reports no warnings, unresolved references/citations, or over/underfull boxes. Source and PDF SHA-256 values are recorded in `v31_audit_manifest.sha256`.
