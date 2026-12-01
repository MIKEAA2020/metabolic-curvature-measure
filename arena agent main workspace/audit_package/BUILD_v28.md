# v28 editorial revision

## Revision scope

v28 is a presentation-focused revision of `journal_manuscript_v27_connections_draft.tex`. v25, v26, and v27 remain unchanged. The existing analyses, numerical results, and scientific scope are retained; the edits target notation, terminology, prose, organization, and table readability.

## Main editorial changes

- Resolved the local clash between `u(theta)` as the LP upper-bound vector and `u` as a generic selected-flux map: the upper bound is now `bar u`, and the general map in the atomic-measure definition is `f` (with `f=v*` for the FBA selector). Also changed a nearby statement that had implied continuity across every active-set boundary; continuity is now stated conditionally, consistently with the theorem and certified domain.
- Clarified the path-score definition: `1/Delta t` recovers a resolved, grid-aligned slope jump; it is not the usual `1/Delta t^2` estimate of a smooth second derivative. Explained that the historical superscript in `kappa^mu` does not mean contraction with the ambient measure `mu`.
- Distinguished, in one place, the ambient facet measure, sampled peak score, event total variation, and first-difference flux-movement controls, including the distinct maximum/sum operations.
- Removed internal analysis tags E24, E22, and V6 from running prose while retaining manuscript cross-reference labels. The corresponding protocols are described by model/path/reference-physiology terms.
- Tightened the abstract and Introduction to reduce repeated statistical results and use calibrated language for within-panel association, cross-platform evidence, and MOMA order effects.
- Replaced several metaphors and informal headings with descriptive technical wording; explicitly describes the metabolic pathway locations as model-based flux-response results, not direct intracellular measurements.
- Recast the simulated genotype-order pattern as an exploratory, testable hypothesis rather than a validated construction rule. Shortened the companion-theory discussion to identify its scope without a long catalogue of concepts.
- Simplified and ragged the event-regime table columns for readability.

No new biological inference or expansion of the certified domain/path claim was added. The map/path decomposition, value-layer numerical link, and path-specific 3x event-TV/peak result remain scoped as in v27.

## Build and checks

Built on 2026-12-01 with three successful pdfLaTeX passes using the existing microtype expansion workaround. The PDF is `v28_build/journal_manuscript_v28_editorial_draft.pdf` (39 pages). Final pass reports no undefined references/citations and no overfull or underfull hboxes. Source audit: 65 labels, no duplicates, no unresolved references, and all six included figure files exist.
