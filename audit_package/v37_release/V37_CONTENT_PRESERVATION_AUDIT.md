# v37 scientific-content preservation check

**Comparison:** the current `journal_manuscript_v37_audit_implemented.tex` against `/tmp/main_v37.tex`, the pre-pruning source snapshot (SHA-256 `4b88924ad7345a2524f086fe55c198cca3fc2cbe9262c51720dddd7dbcb6f9fd`). That hash matches the pre-pruning manuscript copy in the repository workspace tree, `arena agent main workspace/audit_package/journal_manuscript_v37_audit_implemented.tex`.

## Finding

At the scientific-content level, no complete findings, results, or interpretation section was removed. The Introduction's main-findings paragraph and the computational, transcription/protein, robustness, and Discussion sections remain. The scientific section/subsection map is preserved; the only source labels removed are `sec:artifact-map` and `tab:artifact-map`, both belonging to the analysis-to-artifact navigation table. Supplementary empirical inventories S1--S3 were added in the current source.

The main-science edits are revisions or qualifications, not deletions: the selector result now gives the explicit continuity hypotheses and full proof; the value--flux statement is residual-corrected; empirical scope limits remain; and a knockdown-axis qualifier now matches the stated proof domain. Numerical event, value-slope, association, robustness, and path/map results remain represented in the manuscript.

The removed `Analysis-to-artifact map` and `Reproducibility` subsection were workflow/provenance material rather than scientific findings. In particular, the pre-pruning source itself said the historical 372-check suite had **not** been run against one frozen v37 snapshot; no 372/372 v37 claim was restored. This comparison does not validate all numerical claims or establish that every sentence is unchanged.
