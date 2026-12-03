# Global contraction versus exact RAF semantics — integrated pass 37

## Purpose and outcome

Passes 34–36 established an exact RAF–quantum event interface, basin-wise finite-time convergence and global asymptotics, but left open how the manuscript's global contraction ambition could coexist with several distinguishable RAF fixed labels. This pass closes the mathematical tradeoff and gives a globally contracting repair, while explicitly identifying what it changes.

## 1. Sharp obstruction for any globally contracting composite

Suppose a map on quantum states contracts trace distance by at most q and there are k≥2 distinguishable RAF fixed labels. If it preserves each label's event probability with error at most ε, then

`ε ≥ (1−q)(1−1/k)`.

The proof compares each output with their average and sums the measurement-event bounds. It applies to a whole proposed seven-stage map, not only an individual quantum channel, provided its trace-distance and event assumptions hold. The inequality is sharp: `T(rho)=q rho+(1−q) I/k` on the fixed-label sector attains it. Exact preservation of all k labels is therefore incompatible with q<1, while approximate preservation permits contraction only at a quantitative cost. This result does not require the map itself to be linear.

## 2. A constructive globally contracting bridge

For any exact RAF interface channel E and arbitrary density matrix τ, define the restart mixture `T_lambda=(1−lambda)E+lambda R_tau`, with `R_tau(rho)=tau tr(rho)` and 0<lambda≤1. It is CPTP and globally trace-distance contractive by at most 1−lambda, hence has a unique fixed state. For lambda<1,

`rho_lambda = lambda sum_{n≥0} (1−lambda)^n E^n(tau)`.

As lambda tends to zero, this state converges to the Cesàro projection `L(tau)` from pass 36, even when the unregularized iterations oscillate. The basin weights of the selected fixed state equal the corresponding basin weights of τ. Thus global uniqueness selects an externally supplied mixture of RAF basins; it is not an intrinsic unique RAF selected by pruning.

The exact adjoint event identity becomes `(1−lambda) Π_{D^{-1}(B)} + lambda tr(Π_B τ) I`. If τ is uniform on k fixed RAF labels, the true contraction coefficient is 1−lambda and their worst event error is exactly `lambda(1−1/k)`, saturating the general bound. Thus the construction both reaches global contraction and quantifies the unavoidable semantic deviation on those labels.

## 3. Reconciliation and limitations

This sharpens rather than negates the earlier basin theorem: basin restriction preserves exact event semantics and gives finite-step reset; restart gives global contraction but changes event semantics and chooses basin weights through τ. The selected metric contraction, the globally contracting restart and the earlier projection-induced fixed-point shift are different mechanisms and should not be conflated. None proves that a biological or predictive quantum stage implements restart, that τ has a domain-derived meaning, that the acceptable error is physically justified, or that the remaining seven interfaces and higher categorical structures have been constructed.

## Verification

`checks/semantic_contraction_tradeoff_pass37.py` checks sharpness for 2, 3 and 5 labels at several contraction factors, verifies event identities and target-selected basin weights for a six-state exact interface, and checks Abel selection in an oscillatory two-state example. These checks illustrate the propositions, whose proofs are in the manuscript. The main PDF rebuilt twice (106 pages; unchanged supplement 15). Searched final logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. Structural checks retained all 37 historical anchors and found no missing referenced figures.
