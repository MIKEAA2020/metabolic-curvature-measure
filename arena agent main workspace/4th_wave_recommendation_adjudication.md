# Fourth-wave human review — audit, verification, and adjudication (Pass 2)

**Audit read:** `external_audits/4th wave/Recommendation.docx` (human reviewer).  
**Manuscript checked against:** `journal_manuscript_v22.tex` and the first-pass line-level audit.  
**Not read in this pass:** `metabolic chat session.txt`; it is identified as AI internal thinking, not an independent human review. The PDF human review was handled in the prior pass.

## Executive adjudication

The reviewer’s central concern is persuasive: the current draft does not yet establish that the gene-wise association is robust, independent, or biologically specific enough to support the paper’s strongest applied claims. The correlation (\(r=0.395\), 424 genes) is not intrinsically small, and the manuscript does meaningful tie-break and path sensitivity analyses. But those analyses do not resolve gene dependence, growth-rate/regulon confounding, lack of a matched independent validation cohort, or the overinterpretation of a protein-layer null as translational buffering.

The reviewer is also right that “parameter-free” is too broad if it means independent of modeling choices. The metric has no fitted response coefficient, but it depends on the reconstruction, path, norm, event handling, GPR attribution and a declared seeded tie-break. The five-rule robustness experiment is valuable evidence that the result is not highly sensitive to the tested tie-break variants; it does not make the metric choice-free.

The review slightly understates what the manuscript already does: it reports a baseline-expression partial correlation, several other conditions/paths, a PRECISE arm, and extensive tie-break robustness (lines 1285–1321, 1469–1601). These are legitimate robustness efforts. However, the same-condition independent replication is not demonstrated, and the cross-platform/class sections are internally inconsistent. A static growth-value layer analysis is not equivalent to adjusting the gene-response association for growth-rate effects.

**Recommendation from this audit:** a reject/major-revision decision is defensible in the present state. The strongest route to a persuasive revision is not more prose asserting robustness; it is a prespecified, dependence-aware, confound-adjusted and independently validated prediction analysis, plus narrower claims if those data cannot be supplied.

## Claim-by-claim adjudication

### 1. Main association and gene non-independence
**Reviewer:** the p-value likely overstates significance because genes cluster by operon, regulon and pathway, and growth-rate effects may confound the correlation.  
**Verdict: agree, with a distinction between effect size and inferential p-value.**

- The primary result is reported at lines 1289–1303: Pearson \(r=+0.395\), \(p=2.6\times10^{-17}\), \(n=424\), with a partial correlation of \(+0.269\) after controlling only for the M3D baseline level. The Methods (2097–2110) say Pearson p-values are analytical and permutation tests use random label shuffles. Ordinary gene-wise p-values assume independent gene observations; operon/regulon/pathway co-membership makes that assumption doubtful. Randomly shuffling individual gene labels also destroys the observed block structure, so it is not automatically a dependence-robust test.
- The paper does examine operons and regulons (roughly 1341–1442), but those analyses show clustering/enrichment; they do not correct the uncertainty of the primary correlation for that clustering.
- The manuscript’s value-layer/shadow-price arms (1445–1467) help argue that the association is not simply an objective-value derivative. They do **not** control for measured or predicted growth-rate response as a gene-level confounder. The reviewer’s “growth-rate effects” point therefore remains open.
- A cross-gene correlation within a single contrast is useful descriptive evidence, but the independent unit for generalizing to new conditions is not 424 independent biological experiments. Condition-held-out validation is more informative than an extremely small gene-wise p-value.

**Recommended revision/analysis:**
1. Report effect-size confidence intervals and label current analytic p-values as nominal unless the dependence model is addressed.
2. Add cluster-aware uncertainty: resample/permutate at operon or pathway blocks, or use a justified multi-membership/hierarchical model for operon, regulon and pathway clustering. Explain overlapping memberships and how blocks are formed.
3. Fit a prespecified multivariable model including baseline expression, measured or predicted growth-rate change, and relevant network covariates (at minimum degree/betweenness, active-flux or flux-change burden, GPR class, and carbon/energy regulon membership). Use held-out conditions or an independent dataset for the principal predictive claim.
4. Avoid treating a zero-cost/value-layer result as a substitute for a gene-response growth-rate adjustment.

### 2. “Parameter-free” versus a model-derived metric with declared choices
**Reviewer:** tie-break dependence makes “parameter-free” hard to accept.  
**Verdict: agree on wording; qualify the reviewer’s implication about robustness.**

The abstract calls the burden “parameter-free” (lines 274–276), and the metric discussion repeats the phrase (around 553–566). Yet the empirical metric is explicitly defined for a selected flux layer and declared three-stage lexicographic tie-break (around 571–595); Methods specify seed 20240901 and weights (1999–2035). The path, event norm/threshold conventions and GPR attribution are also choices. Conversely, the manuscript tests four alternative stage-3 rules and reports correlations from about 0.386 to 0.396, with per-gene rank agreement above 0.998 (1523–1601). That is meaningful robustness evidence and should not be dismissed as though the authors tested only one arbitrary solver setting.

The real issue is semantic: “parameter-free” can mean “no regression-fitted coefficient or kinetic parameter,” but it cannot mean “choice-free” or “independent of the model/trajectory/tie-break.”

**Recommended wording:**

> “We define a model-derived rerouting burden with no fitted biological coefficient. It is conditional on the reconstruction, parameter path, event/norm convention, GPR attribution and declared flux-selection rule; robustness to five tested tie-break protocols is reported separately.”

Use “no fitted parameters” rather than “parameter-free” if that is what is intended. Keep the tie-break robustness table and state its scope accurately: it establishes stability within the tested family, not invariance to every selection or modelling choice.

### 3. Protein-layer null and translational buffering
**Reviewer:** \(r=-0.083\) does not demonstrate buffering and is compatible with noise/confounding.  
**Verdict: agree strongly.**

The reviewer’s objection aligns with the first-pass audit. The draft labels the protein result “decisive,” says the transcript association “vanishes entirely” at protein, and presents buffering as the consistent model (1753–1765); Discussion then treats enzyme abundance as quantitatively excluded as a memory carrier (1884–1902). A weak cross-gene correlation does not distinguish translational buffering from low power, measurement error, mismatched time points, proteomic coverage, condition mismatch, post-translational regulation or no true protein response. The manuscript reports no confidence interval/equivalence margin for the key \(r=-0.083\) null in the quoted passage.

**Recommended revision/analysis:**
- Report confidence intervals, p-values and a biologically meaningful equivalence bound for the protein association; quantify detectable effect size given n=366 and the actual missingness/measurement reliability.
- Clarify whether the response is protein abundance, fold change, a maximum across conditions, a same-condition matched change, or a gene-level aggregate. These are not interchangeable.
- Replace “decisive,” “vanishes entirely,” “does not propagate,” and “must” with “no detectable association in this dataset” and “consistent with buffering, but not a direct test.”
- Directly test buffering only with a measurement of translation/protein synthesis or a suitable perturbation/time-course design. Do not infer a mechanism from cross-gene correlation alone.
- Do not use this null to exclude protein abundance/activity as a memory carrier. Abundance is not activity, and the correlation does not cover modifications or complex state.

### 4. Independent validation and the meaning of “robust”
**Reviewer:** an independent validation design is needed.  
**Verdict: agree, while acknowledging the paper has useful but incomplete robustness checks.**

The paper tests alternate paths and response conditions (1469–1521), a PRECISE arm (1314–1321), and four tie-break variants (1523–1601). These strengthen internal sensitivity analysis. But the current source also reports a null PRECISE carbon-switch statistic in Section 5.3 and later says the association is neither platform- nor class-specific in Section 5.9 (1716–1730). Those analyses differ in predictor/response construction and do not constitute a clear same-condition independent replication. The current evidence does not show that a frozen predictor succeeds on an unseen matched carbon-depletion dataset.

**Recommended validation hierarchy:**
1. Freeze the predictor definition, panel rules, and analysis before inspecting an independent dataset.
2. Validate first on a dataset with a closely matched carbon-depletion contrast, strain/background, growth phase and time window; report all gene mapping and normalization decisions.
3. Treat oxygen limitation, acetate switching and heat/stress responses as transfer/generalization tests, not as replicates of carbon exhaustion.
4. Use held-out conditions as the main test of generalization; report correlation and calibration/ordering performance with intervals, not only nominal p-values.
5. Reconcile the Section 5.3 and Section 5.9 conclusions in one table before using “robust across platforms” or “not class-specific.”

### 5. Applied payoff and falsifiability
**Reviewer:** the paper reads as theory plus a modest/confounded correlation and needs a clear applied-sciences payoff.  
**Verdict: substantially agree; the draft has candidate payoffs but has not yet demonstrated them.**

The manuscript proposes several possible applications: gene prioritization, targeted metabolomics of wall metabolites (around 1070–1078), and construction-order planning (1154–1190). These are potentially falsifiable. However, the construction-order result is based on sequential MOMA and must be separated from static FBA curvature; the metabolomics proposal is not tested; and the transcript association is not yet externally validated or shown to add value beyond baseline/network/regulon features. As written, the “applied payoff” is chiefly a set of promising hypotheses.

**Recommended strategy:** choose one primary application and make it operational. For example:
- **Gene prioritization:** predeclare a set of high- versus low-burden genes and a held-out carbon-shift condition, then test whether the metric ranks expression-response magnitude beyond baseline expression, growth-rate response, centrality, flux change and regulon membership.
- **Strain construction:** if retaining the order rule, test it with a clear sequential intervention model and distinguish it from the FBA endpoint; ideally validate selected pairs experimentally or on independent published knockout trajectories.
- **Metabolite prediction:** predeclare specific branch pools, expected direction/kinetic feature, and a public or new time-course dataset; distinguish a predicted concentration kink from a computed flux-map crease.

For a mathematical journal, a rigorously scoped mathematical contribution plus reproducible benchmark may be sufficient, but the paper should not imply an experimentally established translational mechanism. If targeting an applied biology audience, at least one prospective or independent biological validation is important.

### 6. Regulon and growth-rate confounders
**Reviewer:** separate \(\kappa^\mu\) from known carbon/energy regulons and growth-rate confounders.  
**Verdict: agree; this is not resolved by the existing layer analysis.**

The manuscript’s enrichment analysis finds that high-burden genes belong to CRP and other carbon/energy regulons and operons (1341–1442). This is biologically interesting, but it raises a competing explanation: \(\kappa^\mu\) may be acting as a proxy for central-carbon pathway membership, regulon membership, operon membership, or baseline abundance. The partial correlation only controls for baseline expression. The growth-value layer results answer whether the association is carried by the selected objective’s curvature; they do not show incremental explanatory value after controlling gene-level growth response.

**Recommended test:** compare a sequence of models on the same eligible genes: (i) baseline expression only; (ii) baseline plus growth-rate change; (iii) add centrality, active-flux/flux-change and GPR features; (iv) add regulon/pathway indicators; (v) add \(\kappa^\mu\). Report the incremental out-of-sample improvement for \(\kappa^\mu\), with condition-held-out validation. Because regulon/pathway annotations overlap, use an appropriate multi-membership or within-stratum analysis rather than treating all memberships as independent fixed categories. If the effect vanishes after those controls, report that honestly; if it survives, the applied claim becomes much stronger.

## What the reviewer underweights or states imprecisely

1. **Tie-break robustness is substantive.** The five-protocol experiment does more than merely acknowledge a tie-break: it shows small correlation variation and very high rank agreement across tested selections (Table 5.8 and lines 1580–1601). The fair criticism is that this does not make the definition choice-free; it is not fair to imply the tie-break sensitivity was left untested.
2. **The effect size should not be dismissed solely because \(r=0.395\).** The meaningful issue is uncertainty, dependence, confounding and held-out performance. A moderate association can be valuable if it adds reproducible predictive information; a tiny p-value alone cannot establish that.
3. **“Convex” is not the central issue for the correlation.** The concern is dependence among gene-level observations and the model/biological confound structure. The manuscript should address those directly rather than answer with LP convexity or the value–flux theorem.
4. **Venue naming:** the reviewer’s last sentence says “Discover Applied Sciences,” whereas the source/README identify the target as *Discover Applied Mathematics*. Correct the venue name in any response; this is an editorial detail, not a substantive rebuttal.

## Suggested concise response to the reviewer

> We agree that the original wording overstated what the gene-wise correlation and protein-layer null establish. We have revised “parameter-free” to “no fitted biological coefficient, conditional on a declared model, path and flux-selection protocol”; retained the five-rule sensitivity analysis while clarifying its scope; and recast translational buffering as a hypothesis rather than a demonstrated mechanism. We also distinguish the history-dependent sequential MOMA analysis from static FBA, whose fixed-final-condition optimal set is path-independent. To address dependence and confounding, we now report [cluster-aware intervals/permutation], adjust for [specified growth-rate and network/regulon covariates], and evaluate the frozen predictor on [independent matched dataset/held-out conditions]. The main biological conclusion is correspondingly limited to [precise supported claim].

Only use the bracketed claims if the analyses are actually completed. If no new independent data or confound-adjusted result can be supplied, say so and narrow the manuscript’s title, abstract, conclusion and applied claim accordingly; do not write that the concern has been solved merely because the existing tie-break or path robustness tests are extensive.

## Pass 2 disposition

- **Accept:** gene-dependence concern; need for a direct growth-rate/regulon/network-confounder analysis; independent validation; qualification of “parameter-free”; downgrading the buffering mechanism; need for a clearer falsifiable application.
- **Qualify:** the metric is not choice-free, but the manuscript does test substantial tie-break robustness. Use “no fitted parameters” only if carefully defined.
- **Do not answer with:** the small p-value alone, the value-layer identity, or the fact that there are many sensitivity analyses. Those do not replace independent validation or dependence-aware inference.
- **Overall:** the current rejection recommendation is defensible. A revision may be viable if it materially strengthens the validation or narrows the biological claim to what the current evidence supports.
