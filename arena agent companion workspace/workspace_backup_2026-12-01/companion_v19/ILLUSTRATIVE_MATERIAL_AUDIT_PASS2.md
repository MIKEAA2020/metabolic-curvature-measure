# Illustrative-material audit — pass 2

## Scope
This pass continues the user-directed separation of illustrative constructions from non-decorative argument. It makes a targeted move based on textual dependencies and evidence status; it is not a complete line-by-line merit or mathematical-validity audit. A new v19 checkpoint preserves the v18 main and supplement, because a long worked construction and figure were moved.

## Moved in this pass
- The deliberately selected seven-map tanh/linear construction, its box-invariance computation, per-map bounds, chosen adapter realization, explicit numerical contraction theorem and proof, sampled-comparison discussion, and figure are now in `illustrative_supplement.pdf`. The supplement retains the full calculation and makes clear that these maps are not the seven semantic domains or the historical moving-cloud algorithm. The main text retains a short scoped summary, not an application claim.
- The small ordinary simplicial mapping calculation is now in the supplement. The main higher-category discussion still warns that it does not compute the required derived homotopy object or prove either conjecture.
- The selected strict-feedback realization definition and general fixed-convex-projection Lipschitz proposition remain in the main text because other conditional arguments use them. They are repeated in the supplement solely to make its calculation independently readable. The projection set is now explicitly required to be nonempty, so the projection is defined.

The main contraction section was retitled to emphasize conditional results. Its introductory and concluding text now point to the supplement for the selected seven-map model, distinguish the semantic and historical-source cases, and avoid describing an open endofunctor program as closed. The general seven-map product bound is stated for Lipschitz maps, not only synthetic ones. The manuscript's status paragraph now distinguishes local evidence from artifacts known to be in the historical repository.

## Preliminary merit triage of remaining clusters
| Material | Current treatment | Reason and outstanding decision |
|---|---|---|
| Fixed-set projection bound, selected realization definition, and moving-cloud counterexample | Retained | They define hypotheses actually needed by the contraction claim and expose why the historical implementation does not satisfy them. The source-based base-control bound also concerns the deposited code rather than a freely invented match. |
| Historical n=4, wall, Zeno, H/I/J and Keio source audits | Retained for now | Their corrections and caveats adjudicate recorded claims; the fact that source experiments are synthetic does not make counterevidence decorative. Presentation length and raw tables/plots can still be reviewed. |
| Finite-envelope margin and pathwise propositions | Retained provisionally | They prove a special identity for the chosen h=b−E and clarify endpoint versus pathwise behavior, but the margin is not independently established as physical viability. Assess whether their main-text length is justified by a genuine dependency on the original envelope and geometric definitions; otherwise move proofs/construction and retain only the precise conditional claim and limitations. |
| RAF pruning, coend/event mismatch and state-carrying adapter | Retained provisionally | The fixed-feedback versus dynamically reselected counterexample is a concrete obstruction between definitions already in the paper. The chosen reachability channel and state-carrying adapter are synthetic and do not establish biochemical or seven-domain semantics; assess whether their implementation details belong in the supplement while preserving the obstruction and types in the main argument. |
| Explicit feedback–Zeno and projected-depolarizing models | Retained provisionally | Their mathematical fixed-point/scaling claims are conditional on chosen channels and do not identify the semantic predictor. Check which hypotheses or conclusions are actually used by non-illustrative claims before relocating proof and model details. |
| General finite-group selector and exchange-mismatch theorem | Retained provisionally | These are general conditional statements rather than a single toy; actual M4a symmetry is unverified. An independent merit/dependency check is still needed to decide whether they belong in the main argument. |
| SO(3), stochastic area and geometric calculations | Retained provisionally | Some establish general formulas or correct sign/observable errors rather than merely illustrate one choice. Separate general results and counterexamples from implementation-specific examples before any move. |

This is a triage, not an assurance that every retained item meets the user's standard. In particular, freely constructing two objects to agree is not itself an application bridge.

## Validation
`checks/synthetic_supplement_audit.py` checks that all 12 labels moved exclusively from the v18 main file are present in the supplement, including the selected seven-map theorem and the figure; no internal references or labels are missing/duplicated in either file. The 37 historical reconciliation anchors are preserved across the pair: 36 in the main file and `thm:unconditional-banach` in the supplement. All 11 main figures and the one supplement figure are locally present and referenced. The complete selected seven-map source block and the simplicial remark were verified present in the supplement, allowing only the documented scope wording, citation removal and nonempty-set correction. Output is in `synthetic_supplement_checks.txt`. These checks do not certify novel mathematical content.

Full pdflatex → BibTeX → pdflatex ×2 succeeded for the 95-page main manuscript; the 6-page supplement compiled twice independently. Final logs show no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. The two PDFs should be distributed together. The earlier v17 directory remains the location of the detailed evidence/checks; no final external archive is asserted.

SHA-256:
- v19 main source: `1148bc6bc157cb814423e596d955eda9c0a120b8e62c4a1db2d8c5a83698280f`.
- v19 main PDF: `8752f03e51e53fa003cd482a4ee978fab21612266bb11f3a831cbe2d7aeff688`.
- v19 supplement source: `616855cf9ac8ea31c79e612cc43d60f6034b57432189bb63b54aa069beeb6b07`.
- v19 supplement PDF: `2e5c1b5ba525b744d4a16db25fb71649066bf634a03aeaa6e8ad938d2ed3544f`.
