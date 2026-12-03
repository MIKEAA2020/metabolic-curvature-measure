# Homotopy equalizer and ordinary fixed points — pass 24

## Adjudication and strengthening

The existing convex-space result is valid but its path-space contractibility does not depend on a contraction metric or convexity as such. The underlying sufficient condition is that the update T be null-homotopic. The proposition now proves that, for any nonempty metric space and any continuous null-homotopic self-map T, the path-model homotopy equalizer of identity and T is contractible.

The proof concatenates each path x→T(x) with a chosen null-homotopy from T(x) to a fixed q, obtaining a homotopy equivalence to the contractible space of paths ending at q. No ordinary fixed point is required. The prior nonempty closed convex Banach-space setting follows because convexity supplies the null-homotopy; if the metric space is also complete and T strictly contractive, Banach separately supplies a unique ordinary fixed point.

Two contrasting examples make the dependency explicit: translation x↦x+1 on the real line has a contractible homotopy equalizer but no ordinary fixed point; a constant map on a two-point discrete complete space gives the conclusion even though the state space is not convex or contractible. Thus a contractible homotopy fixed-point model alone does not establish an ordinary fixed point, semantic realization or causal recovery.

## Verification and scope

The elementary discrete and translation checks are in `checks/homotopy_equalizer_pass24.py` and `homotopy_equalizer_checks_pass24.txt`; the earlier convex controlled-recovery-path check was rerun separately. These checks do not establish the infinite-dimensional or higher-categorical semantics. The structural audit retains all 37 historical anchors with no missing/duplicate local labels or absent figures.

The main manuscript rebuilt in two final LaTeX passes (98 pages); the unchanged supplement is 15 pages. No searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings appeared. The seven-optic homotopy type and its semantic connection remain open; this pass does not complete the overall merit audit.
