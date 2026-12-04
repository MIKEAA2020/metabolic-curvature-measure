# v27: sequential optimization, tangent limits and order effects

## Main advance

Added `sec:tangent-order-v27` to the manuscript, joining the v25 stateful L1 optimization loops to the earlier smooth transport discussion through an actual theorem, not a diagram.

For finitely many affine-in-depth polyhedral constraint sets, a common exact feasible reference, and nonempty tangent sets, the **entire set of sequential L1 optimizer histories**, including every tie, equals the reference plus depth times the set of tangent optimizer histories, for all sufficiently small positive depths. The proof constructs a uniform bound on all minimizers, then uses the positive slacks of inactive inequalities to establish equality of the argmin sets. Positive fixed deviation caps can be accommodated by reducing the radius. For two fixed normalized selections and an affine readout, their difference is exactly linear in depth inside that radius.

This makes a meaningful distinction from smooth near-identity transport, where under appropriate second-order regularity the order difference is bracket/area order. A nonzero linear signal cannot itself be a finite area-normalized smooth curvature coefficient. Conversely, a vanishing linear term does not establish smoothness or curvature. The theorem gives a result for **sets of optimizer histories**, not a unique coefficient: different solver choices can select different histories at different depths.

A separate two-dimensional Euclidean projection example exhibits an exact first-order signed order difference despite unique projections and release stages. The toy uses L2 projections, whereas the theorem treats L1 updates. `tangent_bridge/check_projection_example.py` independently confirms the closed-form states at four depths; the analytical argument supplies the result.

## Pinned model diagnostic, not an exact certification

`metabolic_loop/` contains the v25/v26 pinned iML model and reference. `tangent_bridge/tangent_order_check.py` classifies active bounds with tolerance `1e-8`, solves the resulting normalized tangent LPs in both orders, records state vectors and tests whether the chosen tangent paths lift to the original bounds. The WT mass residual is `3.84e-13`; numerical classification is not exact equality. Runtime: NumPy 2.3.5, SciPy 1.17.1, OSQP 1.1.3; HiGHS L1 LP tolerance 1e-9. Input model and WT hashes are in the diagnostic output.

Selected tangent biomass coefficients (forward − reverse):

| Pair | Selected coefficient | Selected L1 endpoint-difference coefficient |
|---|---:|---:|
| sdhD–nuoG | +0.00176389 | 1.64463 |
| zwf–gnd | −0.01230639 | 16.85406 |

These are particular solver-selected tangent histories, not extrema or selector-independent coefficients. The first sign differs from the original negative finite-depth v25 signal. This is not a demonstrated contradiction: the finite-depth optimizer selections and tangent selections need not correspond, and feasibility/ties must be resolved.

Indeed, when the selected tangent states are lifted to depth 0.125, the first pair has maximum original bound violation 0.24858 forward and 0.24818 reverse. For the second pair, forward is 0.00031237 and reverse is zero to reported precision. Thus those tangent candidates must **not** be presented as feasible reconstructions at that depth. The classified, highly conservative sufficient-radius estimates range roughly 1.4e-10 to 5.7e-10 across full paths; they are not exact-arithmetic certificates and do not delimit the true applicable regime. Bound-activity tolerance, near-zero slack, input WT residual, optimizer ties and floating-point feasibility are important. `tangent_experiment.json` stores tangent results; the lift checks are in the output log, and selected vectors are in `tangent_states.npz`.

## Preservation and checks

The v26 full manuscript and v21/v22 source/supplements remain unchanged. Built v27 with pdflatex, BibTeX and two further pdflatex passes: **140 pages**, no undefined references/citations, duplicate labels, overfull boxes, or oversized float warnings found in the final build output. Hyperref PDF-string warnings remain from the inherited source. `pdfinfo` was unavailable, so the page count is from the successful LaTeX log. The portable tangent calculation, toy projection checks and finite numerical checks of the tangent LP objective/lift completed (`tangent_bridge/check_tangent_theorem.py`). Typesetting and numerical checks are not independent mathematical proof review.

## Most valuable next step

Certify or refine the active reference state and tangent inequalities, then examine the *range* of order readouts over tied sequential optimal faces. Develop a robust way to compare finite-depth solutions to those faces before interpreting any sign or power law. Separately connect an independently specified causal dynamic law to the v26 path with a bounded tracking defect; no such dynamical or biological connection is claimed here.
