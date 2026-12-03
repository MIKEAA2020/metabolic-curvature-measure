# Bridge step 2 — LP tangent maps and sequential L1 adjustments

## Goal and prior dependencies
Close a concrete part of the missing optimization-to-geometry bridge, using the existing local-uniform adjustment-map result `prop:adjustment-tangent-commutator` and the constructed wall-transport result `thm:kink-wall-bridge`. This is new mathematical work after the completed bounded reconciliation, not an assertion that archived M4a has been empirically validated.

## Main result integrated
`thm:lp-tangent-map` gives sufficient conditions for locally uniform tangent maps of a fixed-matrix, fixed-objective standard-form parametric LP. If the baseline optimum and all small-parameter optima have unique *declared outputs* under L, the RHS is b₀+ε(q₀+Qz), and feasibility/finite optimum/output uniqueness hold uniformly over each compact z-domain, then the output equals x₀+εP(z) exactly for sufficiently small ε, with continuous piecewise-affine P. It does not assume a nondegenerate baseline basis, a unique optimal basis, or unique auxiliary LP variables.

The proof uses finitely many dual-feasible bases. On a compact parameter set, infeasible baseline bases cannot become feasible for sufficiently small ε; positive baseline basic coordinates remain positive, and zero basic coordinates give ε-independent eligibility inequalities. The output-uniqueness assumption makes the candidate affine expressions agree on overlaps, providing a continuous tangent map. The conclusion is exact on each compact set for sufficiently small ε, not merely a fitted asymptotic.

`cor:l1moma-tangent` applies this to the three single/combined sequential adjustment families under those explicitly stated LP and output-uniqueness hypotheses, establishing the local-uniform premises of the prior open-path tangent result. This gives a testable route for the real model, not a proof that it meets the hypotheses.

## Concrete constructive bridge
`ex:l1-order-kink-bridge` gives an unweighted L1 optimization with nonnegative two-dimensional state, first constraint x₁≥ε, second constraint x₁+2x₂≥2ε, and both for the combined adjustment. From the origin, the single optima are (ε,0) and (0,ε). The unique combined solutions from these anchors are (ε,ε/2) and (ε,ε); the mismatch is (0,−ε/2), L1 norm ε/2. The proof establishes uniqueness analytically.

Choosing the piecewise-affine kink v(x)=(0,x₊/2) in the previous step's translation connection gives exactly the same vector wall displacement (0,−ε/2). Thus one fully specified toy optimization-to-transport bridge is constructed, rather than merely comparing slopes. Its choice of kink and connection is deliberate and noncanonical; it is not a realization of the archived biological model or SO(n) transport.

## Source scope and remaining work
Retrieved `scripts/lp_engine.py` from application commit `cb7d8cac0da9090d569dc28c7a1e5da4c4360a40` as `evidence/lp_engine_m4.py` and compared it with the pinned `evidence/m4a_scaling.py`. The actual MOMA LP minimizes the unweighted sum of positive/negative deviation variables, with default cap 5000 per deviation; the separately created weights are not used in this objective. Its flux-relative bounds are affine in ε for fixed reference flux and reaction indices. These facts do not establish output uniqueness near the reference, uniform feasibility, full-row-rank reduced representation, solver/tolerance stability, or availability of the vector tangent maps for any deposited pair. A tie-break may select an optimizer without making the underlying LP output unique. The saved scalar χ rows cannot verify these conditions.

## Checks and build
`checks/l1moma_tangent_bridge.py` uses SciPy/HiGHS to reproduce the exact toy single and combined optima for five ε values, tests a degenerate baseline, and checks a compact parameter grid with nonunique auxiliary solutions but unique projected output. These are numerical sanity checks, not a proof for the historical iML1515 LP. Repeated `checks/application_m4a_fit.py` and `checks/reconciliation_completion.py`; results in `bridge_lp_tangent_regression.txt`. No fresh M4a/FBA solve or biological validation was performed.

The first LaTeX attempt exposed an undefined `example` environment; the new example was converted to a proposition and the complete build rerun. Final pdflatex → BibTeX → pdflatex ×2 succeeded, 91 pages, with no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. Final source SHA-256 `41ba5d20936e936d9c460afaedb2d4f1a8c31a3ae611e930b141656bcd378763`. The new general LP result and its application assumptions still merit independent mathematical review.
