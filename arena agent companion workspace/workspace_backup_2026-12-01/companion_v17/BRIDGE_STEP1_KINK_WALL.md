# Bridge step 1 — flux-map kink to a constructed wall transport

## Objective and dependencies
Build a mathematically explicit connection between the application paper's piecewise-affine flux-kink second difference and a wall-transport observable, without assuming that either is the archived sequential L1-MOMA mismatch or the paper's smooth geometric κ. Dependencies reviewed: `WALL_APPLICATION_BRIDGE.md`, `prop:abelian-wall-defect`, `thm:nonabelian-wall-coefficient`, `prop:adjustment-tangent-commutator`, and `rem:application-wall-observables`. Historical M4a scalar fit scope and M4c event-convolution limitations remain unchanged.

## Constructed result integrated in the manuscript
`thm:kink-wall-bridge` starts from a vector flux map v(x), continuous and piecewise C² near x=0, with one-sided derivative jump J=v'(0+)−v'(0−). On a trivial affine R^m fiber over a two-dimensional (x,y) control plane, choose the translation-valued connection A=v'(x)dy and transport dp=−A. Around a counterclockwise rectangle of width 2ε and height ε, with identity transitions at its two transverse crossings,

- Δp=−ε[v'(ε)−v'(−ε)]=−εJ+O(ε²);
- v(ε)−2v(0)+v(−ε)=εJ+O(ε²).

For a single piecewise-affine kink these are exact negatives, so their L1 norms are both ε||J||₁. A linear positive margin has relative leading endpoint loss ε[ℓ(J)]⁺/h₀+O(ε²). The theorem proves pathwise positivity for sufficiently small epsilon at fixed positive initial margin and bounded one-sided derivatives, for this selected model.

Distributionally, the curvature is v''(x) dx∧dy with atomic wall part J δ₀(dx)∧dy; for the exactly piecewise-affine model its one-sided smooth curvature is zero, and the wall term produces the linear transport. This is compatible with, not a counterexample to, the matched-wall O(ε²) theorem: the selected tangential connection jumps by J dy and is not matched when J≠0. Translation transport is abelian and is not asserted to be SO(n) transport or a physical reset.

The manuscript also shows that a smooth v_sigma gives, for the selected rectangle, leading transport 2ε²v_sigma''(0) while its centered second difference is ε²v_sigma''(0). The factor two comes from the rectangle's width/height convention, and a ratio of norms requires a nonzero coefficient. Thus neither equality of exponents nor this construction makes all M4 observables equivalent.

## Why this is a genuine but noncanonical bridge
The connection and margin are explicitly constructed and the relation proved, rather than inferred from similar exponents. The same flux map permits A=c v'(x)dy for any scalar c, including zero; measured kink data alone therefore do not select this connection or prove a unique physical holonomy. The selected additive fiber and vector output are not the deposited M4a sequential-optimization maps, and the singular wall coefficient is not the smooth-stratum κ. Identifying a physically meaningful bundle, transport law, state/margin readout, wall transitions and actual MOMA tangent maps remains an open bridge. No new experimental or biological validation is claimed.

## Checks and build
`checks/kink_wall_bridge.py` checks the exact piecewise-affine vector identity, L1 norms, connection-scaling nonuniqueness, and a Gaussian-smoothed hinge with the predicted smooth-factor-two limit. Existing `checks/wall_defect_u1.py` and `checks/application_m4a_fit.py` were rerun; `checks/reconciliation_completion.py` checked mapped labels and figure references. Output: `bridge_kink_wall_regression.txt`. These are sanity checks, not a proof of empirical identifiability or a new optimization rerun.

Full pdflatex → BibTeX → pdflatex ×2 build passed, 90 pages; final log contained no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. Active source SHA-256 `62dce5c8bd5dd9f5549a5226cf495e95607450335a180b5a6e9e527992485d01`. Independent mathematical review and the application-specific construction remain open.
