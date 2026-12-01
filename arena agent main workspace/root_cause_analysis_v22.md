# Root-cause analysis of the v22 manuscript

## Mandate and headline

This is a cause-oriented diagnosis, not another list of reviewer comments. I followed the issues down through the manuscript, the human reviews, the AI-generated audit notes, and the available generator for the primary E24 association. The aim is to identify what produces the recurring weaknesses and what must change upstream so they do not return in another wording pass.

**Root-cause conclusion:** the manuscript has no stable, end-to-end **claim contract** linking (i) the mathematical object, (ii) the implemented statistic, (iii) the independent unit of inference, and (iv) the biological/application claim. Several objects that are related but not identical have been narrated as one object: an ambient active-set Hessian measure, a finite-difference statistic on a piecewise-linear environmental path, an event/gene aggregation, a sequential MOMA state update, and a cross-gene transcript association. This construct drift—not poor prose—is the deepest common cause of the mathematical, statistical, and interpretive problems.

A particularly important verification emerged from the available E24 generator and result artifact. The generator computes central second differences of fluxes along the sampled path and takes a **per-gene maximum over reactions**; it does not implement Definition 2.2 as written (which sums ambient facet-tensor norms weighted by an event indicator). The manuscript also reports that the reference-path event measure is entirely concentrated at four designed anchor corners. Thus the headline predictor is at least partly a property of the chosen **composition of the LP map with the designed path**, not yet a demonstrated pure measure of active-set crossings. This is the first issue to resolve before rewriting the abstract.

## Evidence inspected

- The v22 manuscript and all three adjudicated external-audit artifacts.
- The available generator `scripts/e24_measure_kappa.py` in the public repository. Its docstring describes the E24 recalibration; its function `per_reaction_objects` computes
  \[
  D_{2,r}=\frac{1}{\Delta t}\sum_k\left|v_{r,k+1}-2v_{r,k}+v_{r,k-1}\right|,
  \]
  and the gene-level code uses `d2g.max()` over the gene’s associated reactions.
- The corresponding result artifact `download/deepseek_bridge/v5_e24_recalibration.json`, which reports the manuscript’s primary result (\(r=0.3954\), \(n=424\)), total D2 mass 288.7689 at both refinements, and 440 reaction entries above its event threshold.
- Manuscript lines 537–550 define a different event-weighted ambient-facet statistic; lines 1641–1652 say the reference trajectory measure is a four-atom object at the designed anchor corners; lines 1453–1465 separately classify value kinks as anchor corners with no network structure.

These findings identify a code–definition mismatch and a path-composition issue. They do **not** by themselves prove the empirical correlation is spurious. They show that its current interpretation has not been isolated from path design.

## Five-why chains

### A. Why is the central metric’s interpretation unstable?

1. **Why do reviewers question what \(\kappa^\mu\) measures?** The manuscript defines it as event-weighted ambient facet mass, while the reported E24 implementation computes finite-difference curvature of sampled fluxes along a trajectory and then takes a per-gene maximum over reactions.
2. **Why are those not automatically the same?** Restricting a piecewise-affine map \(v^*(\theta)\) to a path \(\theta(t)\) differentiates the composition \(v^*(\theta(t))\). Its slope can change because the active-set Jacobian changes, because the path tangent changes at a designed anchor, or both. Central second differences count the resulting pathwise slope changes unless those contributions are explicitly separated.
3. **Why can an anchor corner create a score without an active-set crossing?** Inside one chamber, \(v^*(\theta)=K\theta+d\). Along a piecewise-linear path the derivative is \(K\dot\theta\). If \(\dot\theta\) changes at an anchor, \(K\dot\theta\) changes even though \(K\) does not. Therefore a pathwise second-difference mass is not automatically an active-set crease mass.
4. **Why did the paper call the score active-set curvature?** The mathematical ambient Hessian, the one-dimensional finite-difference implementation, the event-detection language and the gene aggregation were treated as equivalent without an explicit operator-level derivation and unit test.
5. **Meta-level root:** there was no frozen estimand/implementation specification requiring the paper’s definition, code, units, gene mapping, and validation target to be identical before a number was promoted to a biological claim.

At a point where both the active-set Jacobian and path tangent may change, write the one-sided path-slope jump as
\[
\Delta\dot v=K_+\dot\theta_+-K_-\dot\theta_-.
\]
One possible decomposition is
\[
\Delta\dot v=(K_+-K_-)\dot\theta_-+K_+(\dot\theta_+-\dot\theta_-),
\]
where the first term is an active-set contribution under a specified reference tangent and the second is a path-design contribution. The split convention must be stated; at simultaneous events a smoother path or a symmetric convention may be preferable.

**Root-level resolution:** define and report two distinct quantities if both matter:
- **Active-set score:** only Jacobian jumps at verified chamber crossings, evaluated along a specified tangent, with the gene aggregation explicitly defined.
- **Path-response score:** total variation of the derivative of \(v^*\circ\theta\), explicitly including path corners and parameterization.

Then compare active-set-only, anchor-only and total scores; repeat with a straight path, a smoothly interpolated path, and an alternative anchor schedule. Do not call the total path-response score an intrinsic active-set measure unless those analyses show the network term dominates and the definition matches the code.

### B. Why does “parameter-free” keep attracting criticism?

1. **Why?** The score is described as parameter-free, but its output depends on the chosen model, trajectory, normalization, event thresholds, GPR rule, reaction-to-gene aggregation and lexicographic tie-break.
2. **Why do the five tie-break variants not settle it?** They show numerical stability for five selected rules on one protocol. They do not remove the choices or define a probability distribution over the full optimal face.
3. **Why is an ensemble not an immediate fix?** An expectation over optimal solutions requires a specified measure on a potentially continuous face; the score is nonlinear in fluxes/events, and the tested rules are not samples from a justified ensemble.
4. **Meta-level root:** the manuscript uses “parameter-free” to mean “not fitted to expression data,” while readers interpret it as “no modeling choices.”

**Root-level resolution:** use “no fitted biological coefficients” or “calibration-free with respect to expression data,” followed immediately by the conditional choices. Retain the tie-break robustness as sensitivity evidence; do not promote it to an intrinsic-face theorem or ensemble result.

### C. Why are the headline p-values and “prediction” language fragile?

1. **Why is \(p=2.6\times10^{-17}\) not enough?** It is a gene-row correlation from one primary expression contrast; the analytic test and individual-label permutations treat genes as exchangeable/independent.
2. **Why is that assumption questionable?** Operon, regulon, pathway and GPR membership create correlated response and predictor structure. The manuscript demonstrates such clustering but does not use it to correct the headline correlation’s uncertainty.
3. **Why is baseline residualization insufficient?** It adjusts one covariate (baseline expression), not growth-rate response, regulon membership, centrality, flux-change magnitude or block dependence. The value-layer analysis answers a different question and is not a gene-level growth-rate adjustment.
4. **Why does “predicts” overstate the result?** The reported analysis is primarily association across genes in an observed condition, not performance on a held-out condition/dataset. Path and tie-break sensitivity are useful but not an independent prediction test.
5. **Meta-level root:** the inferential unit and target of generalization were not chosen first. A gene-level association and an environmental prediction claim are being treated as if they had the same replication unit.

**Root-level resolution:** define the target as one of (i) ranking genes within this contrast, (ii) transfer to a new condition, or (iii) forecasting an experimental outcome. Use inference appropriate to that target. For cross-condition claims, hold out conditions or use independent matched datasets. For within-condition gene-level inference, use block-aware uncertainty and explicit multi-membership/confound models. Do not assign an “effective N” by counting operons; estimate dependence with a justified model/resampling design.

### D. Why does the paper infer translational buffering and post-translational memory from a protein null?

1. **Why?** The transcript association is stronger than the measured protein-change association, and a plausible standby mechanism is used to connect them.
2. **Why is that not mechanistic evidence?** A weak correlation is compatible with multiple causes: no protein response, protein stability/turnover latency, data noise/coverage, condition mismatch, post-transcriptional regulation, or genuine buffering.
3. **Why can’t the current assay distinguish these?** It does not directly measure translation rate, protein synthesis/decay, enzyme activity, or modification state, and the manuscript provides no equivalence bound showing the protein association is biologically negligible.
4. **Meta-level root:** the narrative jumps from an observational dissociation to a preferred mechanism because the mechanism makes the theoretical story coherent, not because the measured variables identify it.

**Root-level resolution:** report the protein result as “no detectable association in this dataset,” give confidence intervals/power or an equivalence test, lay out competing hypotheses, and reserve buffering/memory claims for direct measurements or clearly labeled predictions. Do not insert unverified half-life values or claim that proteins are excluded as state carriers.

### E. Why are static FBA curvature and MOMA path memory conflated?

1. **Why?** Both are discussed through the vocabulary of paths, loops and memory.
2. **Why is the shared language misleading?** A deterministic static map \(v^*(\theta)\) returns the same selected output at the same parameter. Sequential \(L_1\)-MOMA instead conditions each step on the previous flux state and can be path-dependent.
3. **Why is the relation not established?** No state-transition theorem connects the static Hessian measure to the MOMA update map or its long-run dynamics.
4. **Meta-level root:** “curvature,” “holonomy,” “memory” and “rerouting” are being used as a unifying metaphor across different mathematical objects without a typed map specifying how one object produces another.

**Root-level resolution:** separate the static FBA map, its path-restricted response, and the sequential MOMA state update into distinct models and claims. Use “curvature mass in a neighborhood/path” only for the quantity actually computed; reserve “holonomy/memory” for a defined history-dependent state map. Treat any connection between them as a hypothesis until proved or experimentally tested.

### F. Why does the paper accumulate many technical claims while the central biological conclusion remains vulnerable?

1. **Why?** The manuscript adds extensive mathematical layers and computational checks, but the central biology rests on one observational correlation and several indirect null/transfer tests.
2. **Why do the checks not close the gap?** Many validate numerical consistency, solver invariance, or related mathematical identities; they do not validate the same biological estimand on independent units.
3. **Why are limitations easy to miss?** Qualifications are dispersed across sections, while the abstract and Discussion state stronger unified conclusions.
4. **Meta-level root:** there is no claim–evidence ledger with one primary claim, its exact data/statistical unit, required controls, external validation status and permitted language. A count of numerical checks is being mistaken for coverage of conceptual validity.

**Root-level resolution:** before any prose pass, freeze a claim ledger. For each headline statement record: object/definition; code function; input data and version; unit of analysis; validation class (proof, numerical check, association, external prediction, mechanism); known alternative explanations; and wording ceiling. Every abstract/discussion sentence must inherit that ceiling.

## Root-cause tree (condensed)

**Observed outcome:** readers find the paper difficult to trust as an applied predictive claim.

- **Construct validity branch:** ambient Hessian ≠ automatically pathwise finite differences; event sum ≠ per-reaction max; path corners ≠ necessarily active-set crossings.
- **Inference branch:** 424 gene rows ≠ 424 independent biological replications; baseline adjustment ≠ growth/regulon/network control; internal robustness ≠ external validation.
- **Causal branch:** transcript/protein dissociation ≠ translational buffering; MOMA path dependence ≠ static FBA holonomy.
- **Communication branch:** “parameter-free,” “curvature mass,” “prediction,” “memory” blur assumptions and evidence levels.
- **Common meta-root:** no single frozen scientific contract linking definition → implementation → inferential unit → falsifiable application.

## What to fix first (profound resolution order)

### Gate 1 — Freeze the estimand and match code to definition

1. Decide whether the primary quantity is active-set-only curvature or total pathwise flux-response variation.
2. Specify the mathematical formula, parameterization, units, event/anchor treatment, norm, GPR mapping and gene aggregation.
3. Make a unit test on a one-dimensional kink, a smooth affine chamber with a bent path, a chamber crossing with a straight path, a gene with multiple reactions, and a gene with no active reaction.
4. Recompute the predictor and all headline numbers from the final implementation. Until then, do not describe the association as active-set-boundary curvature.

### Gate 2 — Establish the theorem’s actual hypotheses

1. Repair the lex-selection proof: the current coordinate-pinning argument confuses existential projection with a universal minimum (lines 2848–2859).
2. Certify the implemented fixed stage-3 selector and tolerances, or weaken the global continuity/PWA claim to the domain actually established.
3. Correct the dual-face gradient and narrow the visibility dichotomy until proved.
4. Keep only measure/TV convergence statements that follow for the selected object and its actual path restriction.

### Gate 3 — Rebuild the biological inference around a target of generalization

1. Define the response as magnitude or signed induction; do not mix them.
2. Re-estimate with dependence-aware uncertainty and prespecified covariates, including baseline expression, growth response and relevant network/regulon features.
3. Compare against centrality/flux baselines and report incremental value.
4. Test the frozen predictor on an independent matched condition or held-out environment. If that is unavailable, downgrade “predicts” to “is associated with.”

### Gate 4 — Separate mechanisms and applications

1. Treat translational buffering and metabolite memory as competing hypotheses, not deductions from null correlations.
2. Keep MOMA sequence effects separate from static FBA; test any proposed bridge independently.
3. Select one applied use case and make its endpoint falsifiable. Label untested engineering workflows as proposals.

### Gate 5 — Rewrite for a single argument

Only after Gates 1–4, streamline the manuscript around: definition → validated computation → calibrated association → limitations/application. Move secondary theorem batteries and speculative mechanisms to appendices or companion work where they do not obscure the primary claim. Replace revision-history comments with a clean source header; generate figures/captions from the final analysis; compile and run the full verification suite.

## Root-level success criterion

The paper is genuinely strengthened only when an independent reader can answer these four questions unambiguously and reproduce the answer:

1. **What exact scalar/tensor statistic was computed?**
2. **Which part of it is network active-set geometry versus path-design curvature?**
3. **What is the independent unit supporting the biological claim, and does the association survive relevant controls?**
4. **What result would falsify the proposed applied use or mechanism?**

A more elegant abstract, a larger number of sensitivity checks, or a manually assigned \(N_{\rm eff}\) will not address the root cause unless these four answers are locked together.
