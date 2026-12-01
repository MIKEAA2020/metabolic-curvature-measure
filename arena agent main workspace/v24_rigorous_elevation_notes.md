# v24 rigorous-elevation draft: mathematical and editorial status

## Files and versioning

- `audit_package/journal_manuscript_v22.tex` is the preserved source manuscript.
- `audit_package/journal_manuscript_v23_root_cause_draft.tex` is the first substantive revision pass.
- `audit_package/journal_manuscript_v24_rigorous_elevation_draft.tex` is the current draft, forked from v23; both earlier files remain intact.

## What v24 adds beyond v23

### A stronger, proved selector theorem

The draft now proves a general finite-polyhedrality result for finite-stage parametric LP selectors. Under compact, nonempty polyhedral fibers and uniqueness of the final selected point on every parameter fiber, the selector is piecewise affine on a finite polyhedral subdivision. The induction uses the standard multiparametric-LP value-function construction and handles fixed tolerance bands on each refinement cell, including the form used by the manuscript's solver. It also adds an exact symmetric decomposition of a path-slope jump into a chamber-Jacobian term and a path-tangent term, and proves that the implemented second-difference sum recovers total path-slope variation when the event stencils are resolved. For a straight transverse crossing, the chamber term is explicitly the directional contraction of the ambient facet Hessian density. The manuscript defines separate reaction-level map, path, and total diagnostics and explains why their per-gene maxima need not add.

It also gives a sufficient fixed-linear-weight uniqueness condition: avoid the finite set of hyperplanes orthogonal to possible edge directions. A continuously sampled weight is generic with probability one, but a probability-one statement does **not** certify this particular fixed seed; that requires an explicit certificate.

### A precise boundary-matching criterion

The draft separates finite piecewise affinity from continuity. A selected optimizer need not be continuous even when the final optimizer is unique at every parameter. A two-stage scalar counterexample makes this explicit. The draft states the exact criterion for continuity on a finite cell complex: affine optimizer formulas must agree on every cell intersection. The Radon-Hessian claims are then conditioned on that continuity property, rather than discarding the measure-theoretic program.

### A more faithful claim architecture

- The empirical E24 predictor is defined by the code-matched finite-difference formula and called a sampled pathwise score.
- Ambient active-set curvature and the gene-aggregated score remain separate until an explicit decomposition identifies them.
- Static FBA, sequential MOMA order effects, and biological memory mechanisms are distinguished.
- The protein and transcript results retain their observed effect sizes; the strong within-panel predictive signal is retained, while out-of-sample transfer and causal interpretations are distinguished as untested.
- Nominal gene-row tests and independent-row resampling are stated plainly; dependence-aware inference and external validation are identified as next analyses, not fabricated as completed work.

## Proof-status distinctions maintained in v24

1. **Proved here:** finite polyhedrality of a fixed finite-stage selector under the stated compactness and unique-final-optimizer hypotheses; continuity iff the cell formulas match on intersections; conditional value--flux distributional identity.
2. **Conditioned, not claimed proved for the full genome-scale domain:** uniqueness of the realized seeded stage-3 optimizer at every parameter; global boundary matching/continuity of the implemented selector.
3. **Numerically supported on reported paths:** solver reproducibility, pathwise finite-difference scores, refinement checks, and value--flux arithmetic on deposited examples.
4. **Still open:** the active-set versus path-tangent decomposition of E24 mass; dependence-aware inference and held-out validation; a finite uniqueness/boundary-matching certificate for the actual model/seed; full synchronization of all secondary terminology and figures.

These distinctions are intended to preserve the paper's mathematical ambition while putting each statement at the strongest level currently justified. In particular, the ambient measure theory is retained; only the unproved bridge from the empirical score to that theory is withheld.

## Verification performed on v24

A structural pass should be run after the next edit cycle. The latest completed check on v23 found balanced braces/environments, no duplicate labels, and no unresolved internal references. v24 has since added a proposition, counterexample, proof, and assumption-label rename. A LaTeX compiler is unavailable in this workspace, so neither v23 nor v24 has been compiled here. No analysis scripts were run and no numerical results were independently recomputed during these edits.

## Next rigorous steps

1. Certify the fixed-seed stage-3 uniqueness condition for the relevant parametric faces, or state exactly which regions/fibers are certified.
2. Check boundary matching of the affine optimizer formulas across all adjacent cells on the modeled domain; if global certification is infeasible, retain the theorem globally and state the applied measure claims on the certified subdomain/path.
3. Derive an exact decomposition at each path event:
   \[
   \Delta\dot v=K_+\dot\theta_+-K_-\dot\theta_-
   =(K_+-K_-)\dot\theta_-+K_+(\dot\theta_+-\dot\theta_-),
   \]
   with a declared convention for simultaneous chamber and path-corner events. Compare active-set-only, path-corner-only, and total pathwise score.
4. Recompute the predictor, figures, and matched-condition analyses from the selected final definition; use dependence-aware uncertainty, growth/regulon/network baselines, and independent or held-out validation.
5. Audit all remaining references to per-reaction “curvature mass” to distinguish the separate M1 sweep measure from the E24 gene-level score, then compile and run the full repository verification suite.
