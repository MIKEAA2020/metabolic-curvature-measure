# v24 audit adjudication — conflicts resolved before implementation

**Decision status:** adjudication only. No manuscript edits were made.  
**Manuscript examined:** `audit_package/journal_manuscript_v24_rigorous_elevation_draft.tex`  
**Basis:** current v24 passages and the available audit/adjudication files. This is a source review, not a clean LaTeX build, independent proof certification, or numerical rerun. The existing structural check passed; compilation and analysis reruns remain outstanding.

## Executive decision

v24 materially improves on the v22 issues: it withdraws the faulty coordinate-pinning argument, states finite piecewise affinity conditionally, separates continuity from uniqueness, defines the E24 score as pathwise rather than ambient-facet mass, adds an exact event decomposition, narrows the visibility statement to the valid contraction identity, and separates static FBA from sequential MOMA. Those repairs should be preserved.

They do **not** close every application/proof obligation. The fixed-seed uniqueness and global boundary matching remain explicitly uncertified. More importantly, v24 still contains a plainly mismatched dual-face gradient, an unjustified extension of the scalar one-signed TV result to the vector pathwise score, inconsistent facet/atom terminology, an overclaimed protein interpretation, and a cross-platform conclusion that is not reconciled with the near-zero PRECISE result. The new path-event proposition is a valid conditional result as written, but it does not itself establish that the deposited E24 score is resolution-independent or predominantly an active-set statistic.

**No recommendation to weaken or remove the core mathematical ambition is warranted.** Keep the ambient measure theory and the pathwise score as distinct objects; correct the remaining proofs and make the empirical claim architecture match the definitions and evidence.

---

## A. Adjudication of conflicting or consequential audit points

### A1. Coordinate-pinning proof: existential versus universal quantifier

**Steelman of the objection.** The old proof defined a set of pairs satisfying an inequality and projected it. Projection is existential, so it cannot encode “less than or equal to every feasible coordinate value.” That invalidates the old argument for coordinatewise minimization and all conclusions relying on that specific construction.

**What v24 changed.** The coordinate-pinning argument is explicitly withdrawn. Proposition `prop:lexpwa` instead uses finite multiparametric-LP subdivision and assumes the final selected face is a singleton on every parameter fiber. Its induction is a plausible standard route: on each prior cell, the preceding value functions are affine; the next stage is an LP with affine right-hand sides; a finite refinement gives affine optimal values and polyhedral optimal-face graphs.

**Decision: repaired as a conditional theorem, not as a model-specific certificate.** Do not reapply the old projection criticism to this replacement proof. The theorem does not establish that the actual seeded genome-scale selector is unique on every fiber. The manuscript itself correctly leaves that certificate open. Keep all global ambient-Hessian claims conditional on the stated selector regularity; do not describe sampled-path checks as proving it globally.

### A2. Fixed seed, genericity, and stage tolerances

**Steelman.** A probability-one statement for a continuously sampled weight says nothing certifying the particular fixed seed. A solver's deterministic return at sampled points is not uniqueness on every face. Exact lexicographic optimization and a tolerance-relaxed implementation can select different maps.

**Current v24 status.** The manuscript now explicitly says fixed-seed uniqueness and global continuity certification remain open. Proposition `prop:lexpwa` also says fixed tolerance bands preserve polyhedrality when their earlier value functions are affine. This answers the broad claim that any nonzero tolerance destroys finite piecewise affinity. It does not, on its own, verify the exact constraints, split variables, solver tolerances, and selected optimizer used by the deployed implementation on every relevant fiber.

**Decision: partly addressed; retain as a major model-specific limitation.** Do not claim the fixed seed is “generic” by probability alone, and do not use the five tie-break comparisons as a uniqueness proof. The theorem may cover the tolerance formulation in principle; a proof-to-code mapping and uniqueness certificate for the actual fixed weights are still needed for global application. Until supplied, empirical claims remain statements about computed paths and protocols.

### A3. Continuity and boundary matching

**Steelman.** A unique final optimizer at every parameter does not guarantee continuity; the manuscript’s own scalar counterexample establishes this. A distributional Hessian measure for the selected map requires continuity (or another suitable BV/regularity framework), not merely finite piecewise affinity.

**Current v24 status.** The text separates uniqueness from continuity and states the cell-intersection boundary-matching criterion. Assumption `ass:lex` makes continuity an explicit condition and notes that global matching is not exhaustively certified.

**Decision: mathematically appropriate conditional framing; certification remains open.** Keep the counterexample and condition. Do not promote empirical event checks into a global continuity theorem. If no full certificate is feasible, state precisely which path/domain claims are directly verified and keep ambient measure statements conditional.

### A4. Ambient facet measure versus E24 pathwise score

**Steelman.** An ambient Hessian is a facet-supported measure; the mass of an entire facet is not the quantity a trajectory crossing samples. A path statistic must account for the directional contraction with the path tangent, path corners, parameterization, and gene/reaction aggregation. A vector-valued flux map does not inherit a scalar convexity argument automatically.

**What v24 changed.** Definition `def:kmu` now defines the implemented finite-difference score directly on the sampled path. Proposition `prop:pathdecomp` gives the exact symmetric split

`Δv̇ = ½(K+−K−)(τ+ + τ−) + ½(K+ + K−)(τ+−τ−)`

and identifies the straight, transverse, single-facet case as the directional contraction of the facet jump. It also states the resolved-event, non-overlapping-stencil condition under which the finite-difference sum recovers total variation of the path derivative. It explicitly declines to identify the gene-level maximum with the ambient tensor norm.

**Decision: accept the new distinction and proposition; do not regress to the old ambient-facet proxy.** The algebraic decomposition and the scalar mesh identity are sound under their stated assumptions. The result is conditional: unresolved or colliding events can cancel, and path corners contribute. It does not prove resolution-independence of the E24 statistic, nor that the reported total is an active-set-only measure. The actual per-event split and reaction/gene diagnostics should be recomputed from source artifacts before making such empirical claims. The time parameterization and normalization are choices and should remain explicit.

### A5. Scalar one-signed total variation versus vector `κ^μ`

**Steelman.** The telescoping proof is for a scalar convex/concave one-dimensional function. A selected vector flux along a path need not be one-signed or convex componentwise; taking absolute jump sums and then maxima over reactions does not preserve the scalar theorem.

**Current v24 status.** Despite the new pathwise proposition, Theorem `Bprime` still says the one-signed regime applies to “the value function and `κ^μ`,” and its proof says `κ^μ` along a `C^1` trajectory is covered. That inference is not established. The empirical path is piecewise-linear, and the score is vector/reaction-wise before aggregation.

**Decision: accept the objection; this is an unresolved mathematical overclaim.** Keep the scalar value-function result. Do not extend it to `κ^μ` unless a separate vector-valued stability theorem is proved under explicit assumptions. Otherwise present 4×/8× agreement only as observed numerical stability for the tested path and implementation.

### A6. Dual-face gradient formula

**Steelman.** In the displayed dual, `y` is the free equality multiplier. The parameter dependence enters the bound terms, so the gradient cannot generally be `−Uᵀy`; the lower-bound dependence is also omitted.

**Direct check against v24.** The primal bounds are `u(θ)=u₀+Uθ` and `ℓ(θ)=ℓ₀+Lθ`, and the dual objective is `u(θ)ᵀw⁺ − ℓ(θ)ᵀw⁻`. On a fixed dual basis,

- `∇Φ = Uᵀw⁺ − Lᵀw⁻`;
- for `g=−Φ`, `∇g = −Uᵀw⁺ + Lᵀw⁻`.

Thus the appropriate image of the optimal dual face is under the linear map `(w⁺,w⁻) ↦ −Uᵀw⁺ + Lᵀw⁻`, not under `y ↦ Uᵀy` as currently written. If a different parameterization is intended, it must be defined and derived from that dual.

**Decision: accept as a definite proof/statement mismatch requiring correction.** The normal-fan/subdifferential area identity may survive after using the correct gradient image, but the current proposition and its claimed numerical verification do not establish the displayed formula. Re-derive the proposition and recheck its toy-LP calculation before retaining the claimed dual-face equality.

### A7. Visibility dichotomy

**Steelman.** The linear contraction identity does not imply that every event with unique optimizers on each side must move the objective, nor that every invisible event lies in a positive-dimensional optimal face. Degeneracy and zero contraction are separate possibilities.

**Current v24 status.** The theorem states the valid identity and exact algebraic criterion `ΔΦ′=0 iff cᵀΔv′=0`; it expressly withdraws the stronger optimizer-face classification.

**Decision: resolved appropriately.** Keep the identity and criterion. Do not restore the earlier dichotomy absent a new proof or a verified counterexample-excluding hypothesis.

### A8. Concavity of affine-RHS LP values

**Steelman of the audit criticism.** A value-function proof must state the convex parameter domain and feasibility/boundedness assumptions; an argument relying casually on finitely many dual vertices can be incomplete if the dual has lineality or no vertex representation in the chosen form.

**Steelman of the opposing claim.** The transcript’s proposed counterexample with value `2θ` does not refute concavity: an affine function is both convex and concave. With a fixed dual feasible set and affine RHS/objective dependence in the displayed form, the value is an infimum of affine dual objectives and is concave wherever finite on a convex domain.

**Decision: reject the claim that ordinary affine-RHS LP concavity is false; retain it with standard hypotheses.** The proof presentation should use a standard polyhedral value-function theorem or carefully handle dual lineality/attainment rather than rely on an unqualified “one of finitely many vertices” sentence. The OR/GPR extension is separate and needs its own precise representation and assumptions; the incorrect affine-RHS objection must not be used to reject it.

### A9. Static FBA versus sequential MOMA

**Steelman of the reviewer concern.** At the same final genotype and environment, the static FBA feasible/optimal sets do not retain the order in which perturbations were introduced. A deterministic selected map returns the same value at the same parameter. Sequential L1-MOMA uses the prior flux as an input and can therefore produce order-dependent iterates/endpoints, but that is a property of the update protocol, not of static FBA holonomy.

**Current v24 status.** The abstract and Discussion distinguish the static map from sequential MOMA and explicitly reject calling MOMA non-return static holonomy. Memory carriers are presented as hypotheses rather than deductions from the weak protein association.

**Decision: substantially resolved.** Preserve this distinction. The sequential result may remain as a protocol-specific MOMA order effect, but it should not be used as evidence that ambient FBA curvature causes biological memory or that the MOMA trajectory persists dynamically in a cell. Any remaining “memory” label should be explicitly operational and tied to the stated update map.

### A10. Dependence, confounding, and the within-panel association

**Steelman.** The observed `r=0.395` is a meaningful descriptive effect size, but ordinary gene-row p-values, row-wise permutations, and gene-wise bootstrap intervals do not account for operon/regulon/pathway dependence. Baseline-expression partial correlation is not adjustment for growth-rate response, centrality, flux burden, or regulon membership. A value-layer diagnostic is not a substitute for those controls.

**Current v24 status.** The manuscript labels the reported tests nominal and explicitly says dependence and other confounding are not addressed. It retains the effect size and distinguishes it from external validation and causal mechanism.

**Decision: accept the caveat; preserve effect size, demote inferential certainty.** Do not invent an “effective N,” assume independent genes, or imply the small nominal p-value establishes generalization. A cluster-aware analysis and growth/network/regulon controls are valuable if source data support them. Otherwise, keep them as explicit limitations and future tests. The transcript association may remain a substantial within-panel signal; the causal/mechanistic claim cannot.

### A11. Cross-platform/class conclusion and rank-agreement comparator

**Steelman.** The main M3D carbon-depletion analysis reports positive same-platform contrasts but a near-zero PRECISE carbon-switch aggregate (`r≈−0.044`), which supports context sensitivity and does not establish independent replication. A different response definition, metric, or dataset in the later 2×2 section cannot silently reverse that conclusion.

**Current v24 status.** Section `v5` calls PRECISE weak/near-zero and says it limits generality. Section `e25` nevertheless says a 2×2 result gives a clean answer that the association is “neither platform-specific nor carbon-class-specific.” It uses a geometric `κ` metric and invokes `ρ=0.99998` as rank-equivalent to `κ^μ`, while the tie-break table separately uses `ρ≈0.99998` for agreement with a TB0-derived comparator. The manuscript must identify exactly which two metrics, genes, panels, and response constructions generate each correlation; similar numbers do not establish that the quantities are the same.

**Decision: unresolved internal contradiction; high priority.** Do not retain the categorical “neither platform-specific nor carbon-class-specific” conclusion until a single arm-by-arm table reconciles predictor, response transform, platform, contrast, panel, `n`, effect estimate, and role (replication vs transfer/sensitivity). Treat PRECISE as a weak/negative transfer result unless that table demonstrates otherwise. Cite and identify the actual GSE64021 study and proteomics accession(s), rather than relying on a general GEO database citation as dataset provenance.

### A12. Response magnitude versus “induction”

**Steelman.** `max |log₂FC|` removes direction and supports a response-magnitude claim, not induction.

**Current v24 status.** The primary association is described as carbon-depletion response magnitude, and the 2×2 paragraph notes that signs flip while the metric tracks magnitude.

**Decision: resolved for the primary result.** Keep magnitude language unless a signed response analysis is separately defined and reported. Recheck remaining legacy uses of “induction” in captions and discussion.

### A13. Protein null and translational buffering

**Steelman.** A weak cross-gene protein association is not an equivalence test and cannot identify translational buffering, exclude protein abundance/activity, or establish a post-translational memory carrier. The alternative explanations include power, measurement error, condition/time mismatch, turnover, and protein-state regulation.

**Current v24 status.** Section `e27` and later Discussion paragraphs are appropriately cautious. But Section `e26` still says the association “stops at translation,” calls the dissociation “striking,” and asserts that capacity is carried at transcript level with translational cost deferred until a bottleneck. These claims outrun the data and conflict with the more careful passages.

**Decision: partly corrected, not resolved.** Keep the observed protein statistics and the hypothesis, but remove or recast the causal/mechanistic claims in `e26`. Report uncertainty/equivalence bounds only if computed; do not add unsupported half-lives or an unspecified assay model. Distinguish abundance from activity and do not infer a memory substrate.

### A14. “Parameter-free” and model-choice wording

**Steelman.** The score depends on a reconstruction, path, parameterization, norm/event convention, tie-break, and GPR aggregation. It is not choice-free. The five-rule experiment is substantive robustness evidence but covers only that tested family.

**Current v24 status.** The definition and remarks call these choices out, and the text says “parameter-free” is not used as a synonym for choice-free.

**Decision: resolved in substance.** Prefer “no fitted biological coefficient” if needed; retain the conditional protocol description and the limited scope of the five tie-break results. Do not average over the optimal face without defining a justified measure and recomputing the analysis.

---

## B. Other audit recommendations: disposition and priority

| Recommendation | Adjudication against v24 | Disposition |
|---|---|---|
| Use a correct codimension-one facet/Hausdorff-measure convention; distinguish tensor-valued Hessian measures from matrices or point atoms | Still needed. Definition `def:mu` multiplies by facet area and calls `δ_F` a Dirac on the facet; proof uses unnormalized `H^{p−1}|_F`; Appendix Bprime calls facet-supported measures “atoms.” These can only be reconciled by an explicit normalized facet measure, and “atomic” is misleading in `p>1`. | **High-priority mathematical terminology/definition fix.** Define the measure as a facet density times `H^{p−1}|_F`; reserve “atom” for 1D breakpoints or genuine point masses. Keep the Hessian’s output × parameter × parameter tensor type explicit. |
| Restrict the refinement theorem to its proved mesh class | Theorem Bprime says “structured complexes”; the technical proof’s exact argument is for a translation-invariant periodic complex with a specified cell/facet assignment. | **Worth narrowing or proving.** State the proved structured-grid case exactly; mark general unstructured dual-diamond reconstruction as open unless an actual proof is supplied. |
| Preserve weak convergence but qualify total-variation/refinement claims | v24 itself distinguishes weak convergence from TV failure, but overextends the one-signed 1D exception to `κ^μ`. Some quantitative “matched resolution” language may exceed the proof’s sequential-limit result. | **Keep the proven scalar theorem; narrow the vector and joint-resolution claims.** Do not promote numerical M1/E24 refinement agreement into a general theorem. |
| Clarify graph/Forman curvature versus distributional Hessian | The manuscript describes Radon/Alexandrov and Regge objects but does not locally explain that the proposed flux-response Hessian is not graph Ricci/Forman curvature. | **Useful positioning addition.** Briefly distinguish the optimization-response crease measure from combinatorial graph curvature; do not imply equivalence or claim a novelty failure merely from shared terminology. |
| Compare against centrality, active flux/flux-change, GPR and expression baselines | Not completed in v24; enrichment and baseline-level adjustment do not establish incremental prediction beyond these covariates. | **High-value analysis if feasible; otherwise explicit limitation.** Use a frozen definition and held-out conditions; do not claim engineering superiority without this test. |
| Dependence-aware inference and condition-held-out validation | Explicitly acknowledged as unaddressed. The existing row-wise p-values and bootstraps are nominal. | **High-value strengthening; do not fabricate.** Cluster/block or multi-membership inference plus held-out/matched validation if artifacts permit. If not, keep the claim within-panel and state the missing tests. No fixed effective sample size. |
| Add genuinely condition-matched independent expression replication | v24 has several useful sensitivity arms but PRECISE is a near-zero carbon-switch transfer; platforms/contrasts are not all equivalent. | **Worth pursuing, not a prose-only fix.** Separate matched replication from broader transfer tests and report every arm consistently. |
| Protein-null confidence interval/equivalence margin | v24 states no equivalence test, but does not provide a confidence interval or biologically justified equivalence margin in the reviewed text. | **Compute before reporting.** If unavailable, say “no detectable association in this dataset,” not “no propagation.” |
| Repair figure captions and non-estimable `NaN` marks | Prior visual audit found the first two figure captions omitted panels and a robustness figure displayed `nan (n=0)`; no image re-render or figure audit was performed in this adjudication. | **Check against current v24 assets.** Enumerate panels; represent absent estimates as “not estimable (n=0)” rather than a zero-height bar or `nan`. Do not assume these earlier findings were fixed. |
| Improve figure overview, glossary and prose density | Prior audit found technical overload and missing plain-language pipeline diagram; not verified as revised in v24. | **Useful editorial work after mathematical blockers.** Define “mass” and “platform” locally, expand acronyms at first use, distinguish static FBA from MOMA in any schematic. |
| Verify GSE64021/proteomics provenance and accessions | Current Methods still cite the general GEO update for GSE64021 and do not visibly identify a separate proteomics accession/sample construction. | **High-priority provenance check.** Verify study paper, repository accession, sample IDs, time points, matching and mapping before retaining the cross-layer claims. |
| State a falsifiable applied use case | v24 presents candidate follow-ups, but does not show that the metric improves an intervention decision over standard baselines. | **Keep as a proposed use case unless prospectively/independently tested.** Avoid claiming a validated engineering tool. |
| Add unverified effective N, half-life values, or optimal-face expectation | These were proposed in secondary audit material without supported annotation/power/data or a defined measure over the optimal face. | **Reject as stated.** Do not add `N_eff≈180`, unsourced transcript/protein half-life ranges, or an unspecified uniform optimal-face ensemble. |
| Reject the claimed affine-RHS concavity counterexample | The offered example is affine and hence concave; it does not refute the standard dual argument. | **Reject the criticism.** Keep the ordinary affine-RHS concavity result with explicit assumptions and improve the dual-polyhedron proof presentation. |

---

## C. Ordered implementation queue (not yet executed)

### Gate 1 — mathematical correctness and scope
1. Correct the dual-face gradient/optimal-face image derivation and revalidate its toy LP.
2. Remove the unsupported claim that the scalar one-signed TV theorem covers the vector `κ^μ` statistic; align Theorem Bprime’s statement, proof, and captions.
3. Make facet measure/Hausdorff normalization and tensor dimensions consistent; remove “atoms” where the measure is diffuse along a facet.
4. Preserve the conditional selector theorem, but keep fixed-seed uniqueness and boundary matching explicitly uncertified until a real certificate exists.
5. Retain the exact path-event decomposition, while describing the E24 score as a sampled pathwise statistic unless per-event decomposition and resolution conditions are verified from artifacts.
6. Keep the visibility dichotomy withdrawn; retain only the contraction identity and algebraic zero-contraction criterion.
7. Narrow the reconstruction theorem to the mesh class proved; do not generalize the periodic-grid argument by wording alone.

### Gate 2 — empirical claim integrity
8. Reconcile the M3D/PRECISE/GSE64021 arms and the `ρ≈0.99998` comparator in one design table; until then remove the categorical “neither platform-specific nor carbon-class-specific” conclusion.
9. Recast Section `e26` to match the cautious protein interpretation already used in `e27` and the Discussion.
10. Preserve `r=0.395` as a within-panel effect-size result; label gene-row inference nominal and distinguish it from dependence-aware uncertainty, out-of-sample validation, and mechanism.
11. Add centrality/growth/regulon/GPR controls, matched validation, cluster-aware uncertainty and protein equivalence bounds only if actually computed. Otherwise maintain them as limitations/future work.
12. Verify the dataset-specific RNA-seq/proteomics sources, accessions and matching procedure.

### Gate 3 — presentation and release checks
13. Recheck figure captions and `n=0` arms against the actual current figures; add a conceptual pipeline schematic if practical.
14. Clarify curvature terminology against graph/Forman curvature and reduce acronym/parenthetical density.
15. Compile v24 and run the numerical verification suite from the deposited source/artifacts; record failures and distinguish verified reruns from inherited artifact claims.

## Verification boundary

This adjudication does not establish that any deposited numerical result is correct. The E24 generator and JSON artifact were inspected previously but not independently rerun; no analysis scripts, dependence-aware models, external validation, or LaTeX build were run here. The pathwise proposition and dual-gradient calculation above were assessed algebraically against the manuscript text. The mathematical conclusions remain subject to the stated assumptions and to proof/code consistency checks.
