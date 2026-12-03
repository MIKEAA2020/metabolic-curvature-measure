# Selected BA-to-Fisher geometry interface — pass 51

## Outcome

The preceding passes stopped short of an actual geometric state/transport interface. This pass derives one directly from the **existing fixed-sector BA prior space** and the manuscript's Fisher metric. It bypasses, rather than invents, the still-undefined WCIG stage. It is a mathematical interface, not a demonstrated physical seven-stage realization.

## 1. Exact geometry of the selected prior space

For sector weights p_c, the BA priors satisfy `q_cy>0` and `sum_y q_cy=p_c`. With Fisher metric `sum_y dq_y²/q_y`, the map `z_cy=2 sqrt(q_cy)` is an isometry to the product of positive sphere orthants with radii `2 sqrt(p_c)`. Thus the dimension is `sum_c (|Y_c|−1)`.

The distance is the product of the spherical distances; its precise formula is in the manuscript. A two-plane within a sector of dimension at least two has curvature `1/(4 p_c)`, while a plane spanning two different sectors has zero sectional curvature. In particular, simply counting three total outcomes does not establish a two-dimensional curved sphere when fixed sectors split them.

This genuinely generalizes the manuscript's existing full-simplex square-root embedding to the constrained BA state space; it does not identify a WCIG operation.

## 2. Typed transport and the missing loop

Each finite BA step remains in the positive fixed-sector manifold. Straight interpolation gives a selected piecewise-smooth path. Levi–Civita transport along any such path is an isometry of the Fisher tangent spaces; the manuscript supplies its square-root-coordinate ODE. Transport and its dual pullback form a typed tangent/cotangent adapter, and concatenating paths composes those adapters.

However, an optimization trajectory does not by itself provide a closed physical loop. Retracing the same path yields identity holonomy. A separate loop can carry nonzero holonomy; for a simple loop in one three-outcome sector its signed rotation is the enclosed Fisher area divided by `4 p_c`, modulo `2π`. The choice and physical meaning of such a loop remain external.

## 3. Two root-level qualifications

**Open-simplex incompleteness.** Every finite BA iterate is positive, but a finite-cost two-outcome example converges to the boundary. The boundary lies at finite Fisher distance and is outside the open manifold. Finite-step positivity is therefore insufficient for a complete-space contraction argument or automatic transport at the limit.

**Two different connections.** Levi–Civita transport along a chosen BA path is not the manuscript's Fisher-minimal horizontal policy lift. If fixed sector sums are the only constraints and do not vary with the control, zero policy velocity is feasible and is the unique Fisher-norm minimizer. A nonconstant BA update is therefore not that horizontal lift under those hypotheses. Other constraints or a separate vertical dynamics could provide a connection, but require explicit construction and proof.

## 4. What remains unconstructed

The source still needs an actual worldview constraint and information-gain update, a map from its output to the Fisher state, an identified policy connection and a domain-derived loop closing the seven-stage feedback. The prior state, chosen Shannon cost, selected path and tangent/cotangent adapter do not establish those semantics or physical observability.

## Validation and reconciliation

`checks/ba_fisher_geometry_pass51.py` checks the sphere radii and induced Fisher metric, a three-outcome geodesic triangle's holonomy against its spherical area, and a finite-cost BA orbit approaching an excluded boundary at finite distance. The prior BA, posterior-history and Fisher-constraint-curvature checks were rerun, as was the structural RAF audit. Numerical calculations illustrate the proofs rather than establish the physical interface.

The manuscript dependency map now distinguishes this selected BA-to-Fisher route from the missing WCIG-to-Fisher interface and from the Fisher-minimal policy lift. The main PDF rebuilt at 126 pages; the supplement remains 15 pages. Searched logs show no undefined references/citations, duplicate labels, overfull boxes or oversized floats. All 37 historical anchors and referenced figures remain present.
