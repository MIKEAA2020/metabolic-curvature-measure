# Projected optimal-set fan certification plan

**Frozen design date:** 2026-12-07\
**Model:** local repository `data/bigg_models/iJO1366.json` (SHA-256 recorded by the runner)\
**Environment:** glucose uptake capacity 5, oxygen uptake capacity 22; every other bound remains as encoded in that model file.\
**Target and numerical face:** the mathematical target is the primary biomass-optimal feasible flux set, before pFBA and before the final tie-break. The support LPs pin the stage-1 solver-reported objective as an equality; because primal feasibility and the optimum are floating-point, the computed object is a numerical face slice, not an exact-rational optimal set. This is not the pFBA face or the engine's tolerance-banded set.\
**Fixed projection, chosen from central-carbon route interpretation rather than transcript ranking:** `(PGI, G6PDH2r)`, glucose-6-phosphate isomerase and glucose-6-phosphate dehydrogenase.

## What is being certified

At this one environment, certify at the declared numerical tolerance the normal fan of the two-dimensional projection of the solver-reported primary-biomass face onto `(PGI, G6PDH2r)`. The method uses an LP support oracle in readout direction `w`; in two dimensions it constructs the projected convex hull and checks the outward normal of each edge. For the singleton case, coordinate support bounds must be below the declared width tolerance. These checks establish a numerical projected-set classification, not an exact-rational description of the full primary-optimal set.

The numerical check records primal feasibility, equality residuals, bound residuals, dual stationarity/signs, primal-dual objective gaps, and the coordinate-width or edge-support bounds. SciPy/HiGHS solves remain floating-point. The runner re-evaluates the dual Lagrangian lower bound using exact `Fraction` arithmetic on the binary-float LP inputs and returned multipliers, then rounds the result downward. This controls arithmetic in the dual correction but does not make the primal feasibility checks, model construction, or stage-1 objective pin exact; the result remains a solver-tolerance certificate, not a formal rational LP proof.

## Deliberate scope limits

This is **not** the normal fan in all 2,583 reaction coordinates, not a complete environmental fan over the two-dimensional `(glucose, oxygen)` domain, not a certificate for a pFBA/tolerance-banded set, and not an enumeration of all possible projections. The finite-fan theorem is a mathematical finiteness result; this run certifies one biologically declared 2D projection at one parameter point. Environmental coverage and additional projections remain separate work.
