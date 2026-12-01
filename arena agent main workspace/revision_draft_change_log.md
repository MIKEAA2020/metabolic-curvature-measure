# v23 root-cause revision draft — change log

Forked from `audit_package/journal_manuscript_v22.tex`; v22 is unchanged. Draft file: `audit_package/journal_manuscript_v23_root_cause_draft.tex`.

## Substantive changes made

1. Replaced the ambient facet-tensor definition presented as the empirical predictor with the E24 generator's explicit finite-difference formula: sum of absolute second differences divided by the sampling step, followed by the per-gene maximum over associated reactions.
2. Renamed the empirical object in its definition and primary association narrative as a **sampled pathwise flux-response score**. The text now states that active-set crossings and path corners may both contribute, and that ambient measure equality is not established by the displayed computation.
3. Qualified refinement stability as numerical stability on the tested path/resolutions, not parameterization independence or proof of active-set-only meaning. Removed “parameter-free” as a broad property.
4. Rewrote the primary association paragraph to report nominal gene-level statistics and state the unmodeled dependence/confounding and cross-platform limitation.
5. Reframed the protein result as an observed weak negative association, not proof of translation failure/buffering.
6. Reframed the closed-cycle residual and protein null as separate observations; removed the deduction that enzyme abundance is excluded or that metabolite/post-translational state must carry memory.
7. Recast the abstract around the score's implemented meaning, and downgraded causal/mechanistic and general predictive language.

## Not done / must precede submission

- Recompute all figures, secondary analyses, captions, and manuscript occurrences that still call the predictor “active-set curvature,” “crease mass,” or “measure” and reconcile them to the actual implementation. This pass changes the central definition and primary narrative only; terminology elsewhere is not yet globally reconciled.
- Decompose the pathwise finite-difference mass into active-set Jacobian jumps versus path-tangent/anchor-corner contributions. Test straight and smoothly interpolated paths and alternative parameterizations.
- Run dependence-aware inference and prespecified covariate/baseline comparisons; assess incremental performance on an independent or held-out condition.
- Repair or weaken the lex-selection regularity proof (the current existential projection argument is insufficient for a universal minimum condition), then re-evaluate dependent theorem claims.
- Reconcile all numerical values and regenerate figures from the final code; compile TeX and run the project's verification suite.

This is a substantive but incomplete revision draft, not a corrected final manuscript. No numerical claim has been independently recomputed in this pass.

## Additional edits in this continuation

- Retitled the working draft to describe pathwise flux response and association, rather than a measure that predicts regulation.
- Replaced the Introduction’s over-unified narrative with an explicit distinction between ambient measure, sampled pathwise score, sequential MOMA, and exploratory association.
- Replaced the translational-buffering mechanism story with competing explanations and a falsifiable matched-measurement test.
- Reframed the value-layer comparison so the ambient coupling theorem is not used as proof that the gene-level empirical score is the same mathematical object.
- Corrected the primary figure caption to match the implemented statistic.

- Recast the metabolite-memory passage as a falsifiable, explicitly untested follow-up; revised limitations to foreground construct validity, gene dependence, and path/selection dependence.
- Qualified global lex-selector regularity in Methods pending repair of the coordinate-pinning proof; this prevents the draft from presenting an unresolved proof step as settled.

- Promoted the unresolved lex-selector regularity from a theorem to an explicit assumption; weakened the value--flux result to its conditional linear-distribution identity and removed the unproved unique-optimum/degenerate-face dichotomy. The invalid existential-projection proof has been withdrawn and replaced by a precise status note.

- Replaced the unsupported event-classification corollary with a scope remark, removed its downstream uses, and corrected the theorem proof to a conditional distributional identity. The reported four anchor locations are now explicitly not interpreted as pure active-set atoms pending decomposition. Same-platform arms are labeled as such, not independent replication.

- Rewrote the value-layer comparison and Methods language to avoid claiming the empirical score is necessarily an ambient flux-layer measure. Statistical Methods now state that nominal tests, permutations, and bootstrap resample gene rows independently and do not model gene dependence. Removed a duplicated cross-platform paragraph and corrected assumption references.

## Current draft status after this pass

The draft now also:

- Separates the static selected FBA map from history-dependent sequential MOMA, and replaces the “parameter holonomy” scaling claim with a local curvature-measure mass bound that does not reuse MOMA slope data.
- Downgrades the gene-level regulon/operon and metabolite narratives to associations or proposed tests, and distinguishes score enrichment from ambient sweep curvature.
- Replaces the unproved lex-selection lemma with an explicit pending regularity assumption, withdraws the invalid coordinate-pinning proof, and weakens the value--flux theorem to a conditional identity without the unsupported optimal-face dichotomy.
- Rewrites the relevant value-layer, trajectory, and tie-break passages to avoid calling the tested score an intrinsic active-set measure or treating same-platform contrasts as independent validation.

Structural checks on the draft found balanced braces/environments, no duplicate labels, and no unresolved internal references. A LaTeX engine is not available in this workspace, so compilation remains unverified. The manuscript is still a **working draft**, not ready for submission.

### Critical remaining work, in order

1. Build an implementation-level decomposition of the E24 score into active-set Jacobian changes and path-tangent/anchor-corner changes; rerun the score under straight/smooth paths and alternate parameterizations.
2. Recompute the headline association and all linked figures/captions, then use dependence-aware inference and predeclared growth/regulon/network baselines; independently validate on held-out or matched external conditions.
3. Supply a correct proof of the implemented lex selector's regularity, or narrow the mathematical results and all dependent claims to the verified domain.
4. Complete a global terminology/data-lineage pass across remaining analyses that use “curvature mass” for distinct M1 sweep quantities versus the E24 gene score. Reconcile citations, figure files, artifact versions, and every numerical statement.
5. Compile with the target LaTeX toolchain and run the repository's full numerical verification suite after the analyses and text are synchronized.

No analysis scripts were executed in this pass, and no numerical results were independently recomputed; the changes are evidence-calibrated manuscript edits based on the inspected generator, result JSON, source manuscript, and prior adjudications.
