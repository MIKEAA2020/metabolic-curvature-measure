# Adjudication of `external_audits/4th wave/neon review.txt`

## Scope and verdict

I read this file against the v22 manuscript and the two human-review adjudications already completed. It is best treated as a **secondary audit/synthesis of the recommendation**, not as independent evidence: it restates the same four concerns (dependence/confounding, “parameter-free,” the protein null, and applied payoff) and then proposes remedies. Several core concerns are valid, but some proposed numerical claims and remedies are unsupported or would make the manuscript less accurate if adopted verbatim.

**Bottom line:** use this file to sharpen the revision agenda, not as text to paste into the paper. In particular, do not report an assumed “effective N≈180,” do not invent a uniform ensemble over the optimal face, and do not attribute the protein null to enzyme half-life or translational buffering without evidence. The useful additions are the explicit within-regulon/growth-sector confound question and the demand for a falsifiable applied use case.

## Point-by-point evaluation

### 1. Dependence, regulons and growth-rate confounding
**Verdict: core concern valid; proposed “effective degrees of freedom” number is not.**

The manuscript reports \(r=0.395\), \(n=424\), and an analytical gene-level p-value in lines 1289–1303. It controls for baseline expression, but not for operon/regulon dependence or gene-level growth-rate response. Its operon analyses and permutation tests (around lines 1386–1405 and Methods 2112–2117) concern curvature clustering/enrichment; they are **not** a cluster-robust test of the primary curvature–expression correlation. The enrichment of CRP/Cra/Fnr targets can be interpreted as biological context, but it also raises a plausible alternative explanation: \(\kappa^\mu\) may partly proxy membership in these regulons/pathways.

However, “about 180 transcription units” is asserted without an annotation source or a calculation, and the number of operons is not automatically the effective sample size. Regulon membership is overlapping; operons vary in size; gene-level residual correlation can vary by block. A single \(N_{\rm eff}\) cannot be obtained by simply counting clusters.

The proposed regression with CRP/Cra indicators is a reasonable sensitivity analysis, but it does not by itself solve dependence. It should be paired with block-aware uncertainty and a held-out-condition test. A “growth-rate sector” control also requires an operationally defined variable and matching data; citing C-line/R-line concepts alone does not control the manuscript’s gene-level response.

**Use in revision:** retain the confound question; do not claim a fixed effective N. Specify cluster definitions from a named annotation; model overlapping regulons explicitly; report cluster/block bootstrap or an appropriate multi-membership model; include baseline expression, a defined growth-rate-response covariate, network centrality/flux baselines and GPR class; and validate on held-out conditions. Treat gene-level p-values as nominal until dependence is addressed.

### 2. “Parameter-free,” tie-breaks and an optimal-face ensemble
**Verdict: wording criticism valid; proposed ensemble conclusion is not.**

The text calls the score “parameter-free” (abstract and around lines 553–566), while fixing a three-stage selector, a seed/weight vector, a physiological path and event/GPR conventions. The five tie-break protocols show important empirical stability (lines 1523–1601), but they do not make the metric intrinsic to the entire optimal face.

Replacing “parameter-free” with “calibration-free” could be acceptable only if defined as “no expression-fitted coefficients or kinetic constants.” The clearest wording is **“no fitted biological coefficients, conditional on the stated reconstruction, path, event/norm convention and flux-selection rule.”**

The suggested \(\mathbb E_{\nu\sim\mathcal F_{\rm opt}}[\kappa^\mu(\nu)]\) is not ready to adopt. The distribution \(\nu\) on a continuous optimal face is unspecified; the metric is nonlinear in the selected flux/event structure; and five hand-chosen tie-breaks do not estimate an expectation over all optimal solutions. An ensemble could be a new, useful analysis, but it needs a justified sampling measure, reproducible sampling algorithm, and recomputation of the association. Do not call TB0–TB4 proof that the predictor is an intrinsic property of the face.

### 3. Protein-layer null and the proposed half-life explanation
**Verdict: agree that the mechanism is overclaimed; reject the unsupported numerical half-life story.**

The reviewer is right that \(r=-0.083\) (n=366) is compatible with several explanations, including no detectable protein association, limited power, noise, condition/time mismatch, protein stability, and regulation after transcription. The manuscript currently calls it decisive and infers translational buffering (lines 1753–1765 and 1884–1902); this needs to be changed to a hypothesis/observed dissociation, with uncertainty and direct limitations.

The proposed H1/H2/H3 framing is helpful in principle, but the exact half-life values (“>20 h” for enzymes, “3–5 min” for transcripts) are not supported in this file and should not be inserted without primary sources and evidence that they apply to the relevant strain, proteins, conditions and time window. Even correct general half-life ranges would not establish the cause of this dataset’s correlation pattern.

The proposed phrase “demand for regulatory reprioritization” may also overstate mechanism: \(\kappa^\mu\) is calculated from a metabolic LP and a declared flux selection; it does not directly measure regulatory demand. Safer wording is **“model-derived rerouting sensitivity associated with expression-response magnitude in this dataset.”**

### 4. Applied payoff and engineering use
**Verdict: valid question; proposed answer is currently a hypothesis, not a result.**

The paper does contain candidate applied outputs—reaction/metabolite wall coordinates (around lines 1001–1078), gene-level associations, and a construction-order result (1154–1190). What is not shown is that \(\kappa^\mu\) improves an engineering decision over standard pFBA, centrality, active-flux or gene/regulon baselines, or that it prospectively identifies a successful knockout/overexpression target. The text already labels several biological predictions as untested and acknowledges correlation limitations, but the applied payoff remains unvalidated.

The suggested “rank choke-point metabolites and fragile fork reactions before knockouts/pathway insertions” is a useful **future application**, but the current results do not establish that intervention workflow. Keep it as a falsifiable proposal unless a held-out or experimental validation is added. The claim that standard pFBA gives only a static flux vector is too broad: sensitivity and perturbation sweeps can also be run with standard FBA; the paper’s claimed advantage should be demonstrated by incremental decision value, not asserted by contrast.

**Recommended test:** predeclare a held-out engineering task and compare the frozen \(\kappa^\mu\) ranking against baseline expression, predicted growth effect, centrality, flux-change magnitude and regulon membership. Report whether it changes target ranking and whether those changed rankings improve a predeclared outcome. If no such test is available, frame the work as a model-derived prioritization hypothesis, not a validated engineering tool.

## Corrections to the audit’s account of the manuscript

- The existing operon permutation test is not a correction for clustered standard errors in the headline correlation. The audit should not imply that the main association’s dependence has already been handled.
- Baseline-expression residualization is a useful control, but it does not establish independence from CRP/Cra membership or growth-rate response.
- Tie-break robustness is more than a token check; it is meaningful stability within five tested rules. Its scope is narrower than “intrinsic optimal-face quantity.”
- “Consistent with buffering” is already weaker than “demonstrates buffering,” but the current paper still overstates the inference elsewhere (especially “decisive,” “vanishes entirely,” and “must therefore”).
- The file’s proposed revised abstract sentence (“reflecting enzyme half-life hysteresis and post-transcriptional buffering”) would replace one overclaim with another and should not be used.
- It calls some mathematical content “Euler characteristics”; the current manuscript’s relevant discussion is of Hessian/crease and angle-defect measures, not an Euler-characteristic result. Avoid adding that characterization.
- The file names the venue as *Discover Applied Mathematics* in one place and “applied sciences” elsewhere. Keep the journal name correct, but focus the response on the substantive question of audience/payoff.

## Integrated recommendation

1. **Do not insert unverified numbers** such as \(N_{\rm eff}\approx180\), enzyme half-life \(>20\) h, or transcript half-life 3–5 min.
2. **Replace “parameter-free”** with a scoped phrase such as “no fitted biological coefficients, conditional on the declared model and selection protocol.” Do not present an optimal-face ensemble unless it is actually defined and computed.
3. **Revise the protein interpretation** to report a weak/null association and competing explanations; add confidence intervals/equivalence bounds or direct translation measurements before making a mechanistic claim.
4. **Add confound-aware and dependence-aware analyses** if the source data support them. Do not infer significance from a manually assigned effective N.
5. **State one falsifiable applied use case** and distinguish an untested workflow from a demonstrated result.
6. **Keep the previous critical mathematics fixes in the revision queue:** the lex-selection proof’s existential/universal error, pathwise metric definition, dual-face gradient, and static-FBA/MOMA separation are not addressed by this audit file.

**Disposition:** the file is useful as an agenda, not as a ready-to-apply revision. Its strongest insights are already represented in the two human-review passes; its unsupported numerical and ensemble prescriptions should be rejected pending data and a rigorous method.