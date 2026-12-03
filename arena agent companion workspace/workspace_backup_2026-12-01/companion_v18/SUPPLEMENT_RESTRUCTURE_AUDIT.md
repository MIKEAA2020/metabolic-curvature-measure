# Separate audit — illustrative constructions moved out of the main manuscript

## Scope and decision
This is a targeted restructuring pass, not a claim that every illustrative or synthetic construction in the manuscript has been reclassified. The user requested that illustrative constructions be delegated to supplements and that internal strengthenings be non-decorative. A new v18 checkpoint was justified by the content move; the v17 source and PDF remain unchanged.

## Material moved intact in substance
The separately compiled `illustrative_supplement.pdf` and `.tex` contain the former selected kink–wall transport construction and scope discussion, the explicit two-dimensional sequential L1 example, the symmetric L1 example and tie-break illustration, the deliberately selected symmetry-compatible wall construction, its ordinary-symmetry obstruction, and the combined toy chain. Statements, proofs and qualifications are preserved, with references to material outside the supplement rewritten in plain descriptive form and one display reformatted. Supplement theorem numbering is independent of the main paper. Its introduction explicitly says the models are not derived from the deposited M4a optimization, an application-specific physical connection, or a biological system.

Five original labels moved exclusively to the supplement: `ex:l1-order-kink-bridge`, `prop:symmetric-l1-mismatch`, `rem:symmetry-wall-l1-example`, `thm:kink-wall-bridge`, and `thm:symmetry-kink-wall`. No reference to them remains unresolved in the main manuscript.

## Material retained or reframed in the main manuscript
- The general conditional LP/tangent, symmetry-selector and order-mismatch results remain. Retention is not an independent certification of their novelty, importance or application; a later merit audit can assess that.
- A short conditional proposition retains the mathematical obstruction: an ordinarily reflection-equivariant flux kink has an invariant derivative jump, so it cannot equal a nonzero anti-invariant vector up to a nonzero scalar. The proof no longer depends on the moved constructed wall theorem and explicitly disclaims any verified application symmetry.
- A brief main-text scope note and the M4 discussion direct readers to the supplement and emphasize that the chosen examples do not establish an M4a/physical bridge. The future-problems section was updated accordingly.
- Existing finite-envelope constructions, the selected RAF/channel optic model, synthetic contraction material, pinned-network counterexamples and earlier illustrative examples outside this targeted set remain in the main manuscript. In particular, this pass does not decide whether each belongs there; their possible relocation should be assessed by actual argumentative dependence and evidence status, not by a blanket rule that all models are decorative.

## Integrity and build checks
`checks/supplement_restructure_audit.py` confirms all five removed main labels occur in the supplement, no missing internal `ref`/`eqref`/`autoref`/`cref` references or duplicate labels in either file, all 37 historical reconciliation anchors remain in the main file, all 12 figures are present and referenced, and the supplement is signposted and explicitly scoped. `supplement_restructure_checks.txt` records output. These checks are not a full semantic audit or a proof of mathematical novelty.

The main manuscript completed pdflatex → BibTeX → pdflatex ×2 and is 97 pages. The supplement compiled twice independently and is 3 pages. Final logs showed no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. The main file links to the supplement by filename; the two PDFs should be distributed together. The earlier v17 working directory retains the existing checks and evidence; v18's data-availability note states that location rather than implying those directories were copied. No final external archive is asserted.

SHA-256:
- v17 source unchanged: `0073b399993cf8417bc23619779bb03848f12b238bb9a454c11388baaaf66edf`.
- v18 main source: `ecd98f6389a6b139ab1d1447093f30c80e2c7ebd140d9251bcf4b921c7c6b390`.
- v18 main PDF: `71d56744f40341d7fc30c9f43d5cd55ac77e0e37e54bef5b8e5c2bc58ab35367`.
- supplement source: `61192d8bbc638370913dcb4667131a82015e23dd4f527f9355bcbc0a22a08d5d`.
- supplement PDF: `36b370d3c5930d09557da6dbd6815e766dd4bbc8418042d4a665a80268436a5d`.

## Next appropriate pass
Assess remaining model-based material by whether it is necessary for a theorem/counterexample about existing manuscript objects or merely illustrates an arbitrarily chosen construction. Move the latter with dependencies and caveats intact; do not remove a counterexample merely because it is finite or synthetic. Any independent verification of remaining historical claims should be separately scoped and reported.
