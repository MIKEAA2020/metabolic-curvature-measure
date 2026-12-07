# Review 1 assessment against the current companion source

- **Status:** Standalone assessment of Review 1; it contains no comparison with the other reviews.
- **Target:** The companion theory manuscript.
- **Current working baseline:** `companion_v46/companion_categorical_v46.tex`, including the v47–v48 addenda, the conditional common-frame multiwall extension, and the general monoidal homotopy-coend optic theorem.
- **Historical comparator:** v15, used only to identify what in the review has since changed.

## Scope

This note assesses only the linked UUID review against the current companion source. It makes no claims about agreement, disagreement, or relative recommendations across reviews. v15 is used only as the historical comparator for changes made in the current source.

The current v46 source is the most developed companion source in the workspace, although its own banner calls it a research checkpoint rather than a submission-ready release. The empirical and companion papers are related parts of the same project; this review names the companion theory manuscript, so the point-by-point assessment follows that target.

## Review 1 points checked against current v46

| Review 1 concern | Assessment against the current v46 source | Status |
|---|---|---|
| Strict-feedback representatives are not formally bridged to coend optics. | v46 supplies a Set-level coend normal form and a translation when a residual selector is supplied. It explicitly does not claim a canonical translation of bare strict-feedback triples; a selector may be absent or non-unique. | **Partly addressed and correctly scoped.** The seven proposed semantic domain interfaces remain unconstructed. |
| ∞-categorical composition, univalence, and fixed-point claims are sketches. | v46 now proves a general homotopy-coend optic $\infty$-category for any small monoidal base, and gives an expanded selected-feedback construction over a cartesian base with explicit mapping spaces, composition descent, block-cut identities, associativity/unit coherence, and fixed-object descent. Both higher-category proofs are hand arguments under their stated hypotheses, not formalizations. | **Substantially addressed at the abstract optic-target and selected-cartesian levels.** The general monoidal optic theorem does not supply a noncartesian selector evaluation or the requested seven-domain semantics. Domain-derived selectors and application fixed-point identification remain open; do not transfer the abstract theorems to those applications. |
| Wall/reset expansion and matching condition O3. | The v15 U(1) example has zero tangential connection traces on the wall but a nonzero `g⁻¹dg = i a₁ dx` for `g=e^{i a₁x}` when `a₁≠0`; it therefore does not satisfy O3. v46 distinguishes matched frame transitions from physical resets and reclassifies the historical example accordingly. | **Source-level correction made.** The old simulation battery was not independently replayed in this assessment. |
| The `0.697` product bound is conservative relative to a 375-configuration grid. | `0.92⁶×1.15≈0.697` is a sufficient bound for the selected synthetic map family. The historical grid uses a different moving-cloud/nearest-neighbor update, so its observed rates neither refute nor calibrate that global bound. v46 treats the product as sufficient, not tight, and distinguishes the fixed-set operator from the historical grid. | **No mathematical defect follows from the grid comparison.** Sharpening is optional unless a tighter bound is needed for a stated application. |
| Raw algorithmic-envelope curvature and ratio-form viability curvature need a relation. | v46 distinguishes the raw envelope statistic from margin-normalized viability curvature, gives a Bregman-margin obstruction to automatic identification, and does not claim a universal domination. | **Concern appropriately narrowed.** Any comparison remains margin- and hypothesis-specific. |
| Generalize the maximal-RAF terminal-coalgebra result to arbitrary Set functors. | The v15 theorem is a finite, posetal/powerset result. v46 keeps that scope rather than implying an arbitrary Set-functor theorem. | **Optional generalization, not a defect in the stated theorem.** |
| Operational restoration controls do not match the formal return-to-`x*` criterion. | The v15 formal intervention criterion requires restoration toward the reference state, while a threshold endpoint alone does not establish that. v46 distinguishes the historical endpoint flag from the full intervention/pathwise criterion. | **Interpretation clarified;** matched restoration controls remain absent. |
| General residual-dependent filtered colimits are not proved. | v46 states the adapter-level result and does not claim a general result for arbitrary nontrivial residual diagrams; it also supplies counterexamples to unrestricted colimit existence. | **Properly scoped.** A blanket extension would require additional hypotheses and is not a safe repair. |
| Endpoint small-loop bounds do not prove pathwise viability. | v46 separates endpoint erosion from a pathwise estimate that requires bounds on horizontal derivatives and auxiliary-state variation. The current source adds a common-frame multiwall holonomy bound and conditional endpoint/pathwise margin corollary. | **Partly addressed with explicit conditions.** Curvature alone is not a pathwise certificate; the multiwall extension requires a supplied common frame and verified derivative/variation constants. |
| Independent biological-network benchmarks are needed. | The v46 mathematical certificates and historical network examples do not supply an independently designed dynamical benchmark. | **Open.** This needs external evidence, not stronger wording. |
| References, figures, and readability need checking. | The current structural script reports 494 labels, 757 reference uses, no missing reference targets, no wrong-type references, and no missing image files. It also reports 16 uncited bibliography keys and two unreferenced figure labels. | **Structural check only.** Manual editorial triage, a fresh TeX build, and visual inspection remain outstanding. |

### Review 1 disposition wording

The review recommends acceptance **after the authors complete the requested revisions**, without requiring that this reviewer personally re-review the manuscript. Those clauses are compatible; my earlier claim that they conflicted was incorrect and is withdrawn.

## Current-v46 residual issues

1. The general monoidal homotopy-coend optic category and selected cartesian feedback construction are proved at the abstract level. The seven semantic optics, noncartesian selected-feedback comparison, and application-derived interfaces remain open.
2. The current proof audit is targeted rather than line-by-line; historical simulation batteries and independent biological benchmarks have not been replayed here.
3. The pathwise estimates remain conditional on constants being valid over the full loop. The multiwall result additionally assumes a common-frame distributional connection; constructing it from general incidence data is conjectural, and none of these margin bounds alone proves viability-kernel invariance.
4. There are 16 uncited bibliography keys and two unreferenced figure labels to triage manually.
5. No TeX engine is available in this workspace, so no current PDF was built or visually inspected. The source remains a research checkpoint, not a verified release.

The structural audit output in `companion_v46/structural_audit_v46_output.json` was refreshed from the current source. It is a static check, not a proof verification or compilation.

## What is pending

Review 2 and the editor’s note (Review 3) also have separate v46 adaptations. This note remains Review 1 only; it makes no between-review claims. The joint comparison is in `external_audits/4th wave/companion paper audit/three_review_joint_synthesis_v46.md`.
