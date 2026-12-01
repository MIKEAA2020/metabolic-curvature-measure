# v35 standalone abstract and conceptual schematic checkpoint

v35 is a single front-matter/conceptual-figure checkpoint based on v34; v34 remains unchanged for comparison or restore.

## Changes

- Reworked the abstract to stand alone for readers who have not seen the paper: it explains FBA, the selected flux pattern, the pathwise score and gene aggregation, the piecewise-affine result and continuity condition, the certified scope, and the primary transcript/protein findings with limitations. Rough LaTeX word count: 264 (within the 300-word range).
- Updated the ten author keywords and embedded PDF metadata keywords around the paper's core constructs, methods, organism, and empirical domain.
- Added a conceptual schematic after the Introduction's three-object map. It deliberately splits the full-parameter-space Hessian branch from the prespecified-path score branch, then shows reaction-score/GPR aggregation and the transcript comparison. The caption states the continuity condition and noncausal scope; arrows do not imply identity between the two curvature objects.

## Preservation and build

All prior labels remain and the new figure label is unique (69 total labels); references and citation keys are intact. The source now has seven figure inclusions (the six prior figures plus the schematic); tables and equations are unchanged. Three-pass pdfLaTeX build completed using the established microtype workaround. PDF: `v35_build/journal_manuscript_v35_standalone_abstract_schematic.pdf` (42 pages). Final pass has no unresolved references/citations, warnings, or over/underfull boxes. SHA-256 values are in `v35_audit_manifest.sha256`.
