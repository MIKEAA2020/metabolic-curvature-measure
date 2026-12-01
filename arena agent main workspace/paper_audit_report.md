# Line-level audit report

## Manuscript audited
**“A discrete curvature measure for flux balance analysis predicts transcriptional regulation in *Escherichia coli*”** (`journal_manuscript_v22.tex`), with its bundled reference file, README, and figures.

**Overall assessment: major revision required before submission.** The manuscript has a coherent and potentially interesting central idea—the distributional Hessian of a piecewise-affine flux selection is concentrated on active-set interfaces—but several conclusions currently outrun the definitions and evidence. The most consequential problems are (1) the ambient facet measure is not connected rigorously to the proposed path metric, (2) the “visibility dichotomy” contains an unsupported/false implication beyond the valid contraction identity, (3) closed-loop memory from a history-dependent MOMA procedure is attributed to a deterministic static FBA map, and (4) the transcriptional response is measured as absolute response magnitude but repeatedly described as induction. There is also an internal contradiction about whether the association is platform- and perturbation-class-specific, and a dual-gradient error in the proof of the dual-face proposition.

This is a review of the manuscript’s reasoning, definitions, internal consistency, and presentation—not an independent replication of all reported calculations. The supplied ZIP contains the manuscript, references, README, and six figures, but not the analytical scripts/result artifacts described in the text. All 62 internal labels/references, all 29 citation keys, and all six figure paths resolve in the supplied package. No TeX engine was available in the workspace, so I could not compile the source. The reported numerical analyses and tables were therefore not independently rerun.

## Highest-priority findings

### 1. Define the pathwise metric from pathwise flux jumps, not an ambient facet mass
**Lines 472–550, especially 488–493 and 537–550; see also 553–566. Severity: major mathematical-definition issue.**

The distributional Hessian of a continuous piecewise-affine map is naturally written as a facet density integrated against Hausdorff measure, e.g. a sum of 
\([\nabla u]_F\otimes n_F\,\mathcal H^{p-1}|_F\). The manuscript instead calls \(\delta_F\) a “Dirac measure concentrated on facet \(F\)” and multiplies the coefficient by \(|F|\). That can be made consistent only if \(\delta_F\) means *normalized* facet measure; it is not the usual unnormalized surface measure or an ordinary point Dirac. The proof later switches to \(\mathcal H^{p-1}|_F\) (around lines 2580–2585), leaving the convention ambiguous. Also, \(D^2u\) has one output index and two parameter indices, so it is tensor-valued, not simply a “matrix-valued” measure.

More importantly, Definition \(\kappa^\mu\) takes \(A_e=A_{F(e)}\) from the ambient parameter-space facet and sums its norm at a path crossing. The mass of an ambient facet depends on its full area; a path crossing it does not. For a path \(\theta(t)\), the relevant crease quantity is the jump in the path derivative, \(\Delta v'(t_e)=[Dv]_{F(e)}\,\dot\theta(t_e)\) (with an explicit convention for corners, repeated crossings, tangencies, and speed/parameterization). The current formula does not specify that restriction/pullback, and its “parameter-free” claim is hard to reconcile with the explicit \(1/T\) time normalization if the same path is reparameterized.

**Required repair:** give one unambiguous ambient measure convention; define the empirical predictor directly on a parameterized trajectory using pathwise slope jumps or a rigorously defined pullback; state whether the metric is speed-, time-, or path-length-weighted; then rederive the reported values and robustness checks under that definition. Until this is done, the mathematical object called \(\kappa^\mu\) is not fully reproducible from the definition.

### 2. Retain the coupling identity; weaken the “visibility dichotomy” unless a stronger theorem is proved
**Lines 706–748 and proof lines 2516 onward. Severity: major theorem overclaim.**

The pointwise identity \(\Phi=c^\top v^*\) does imply the distributional identity \(D^2\Phi=\sum_r c_rD^2v^*_r\), assuming the stated regularity. The per-event equality \(\Delta\Phi'=c^\top\Delta v'\) is also sound for a piecewise-affine restriction to a path. Those are useful results.

The stronger claim at lines 721–730 is not established: it says an event with unique optima on both sides must move the objective, and that every objective-invisible event occurs exactly inside a positive-dimensional optimal face. The proof (around lines 2520–2535) says that if the value is affine through a switch, “the optimum [would] persist.” That implication does not follow: a degenerate boundary/basis change can change the selected primal flux while adjacent value pieces have the same affine restriction. Unique optima on the two open sides do not by themselves rule out degeneracy at the boundary or a zero objective contraction of the flux-slope jump. The theorem’s identity only establishes that invisibility is the condition \(c^\top\Delta v'=0\), not the claimed exact characterization of the geometry of all such events.

**Required repair:** present the coupling identity as the theorem; state the algebraic visibility criterion as \(c^\top\Delta v'=0\); either provide a valid counterexample-excluding hypothesis and proof for the “iff” characterization, or recast it as an empirically observed interpretation. Audit the 11/12 event classification against the revised statement.

### 3. Separate static FBA geometry from history-dependent MOMA “memory”
**Lines 1126–1151, 1154–1182, 1882–1917; abstract lines 285–288; Appendix lines 2270–2288. Severity: major conceptual attribution.**

A deterministic, single-valued static map \(v^*(\theta)\) returns the same flux vector whenever the parameter returns to the same \(\theta\). It therefore has no closed-loop holonomy in the ordinary state-function sense. The manuscript’s 66% non-return result is instead generated by sequential perturbations using \(L_1\)-MOMA (lines 1144–1151), a history-dependent update rule with a previous flux state. That can produce path-dependent endpoints, but it is a different dynamical/projection model from the lexicographic pFBA map whose Hessian defines the curvature measure. The appendix’s “loop mass” scaling proposition defines \(B(\varepsilon)\) as curvature mass captured by a loop/disk, then interprets it as state drift; curvature mass scaling is not itself a proof of nonzero state holonomy.

The inference that the persistent state “must therefore” be fast and post-translational (lines 1896–1902) is also too strong. A weak abundance/fold-change association cannot exclude protein activity, post-translational modification, metabolites, or other hidden state variables; nor does a proteomic null identify the memory substrate.

**Required repair:** name the MOMA update rule and its initial-state dependence as the source of path dependence; keep it separate from static FBA curvature unless a theorem links the two. Define the state update and loop map mathematically, compare the final and initial states under a specified norm, and distinguish “consistent with a post-translational memory hypothesis” from “must live there.” Recast the loop-scaling result as a statement about the precisely defined mass/quantity actually measured, not automatically as holonomy.

### 4. The primary transcript outcome measures magnitude, not induction
**Lines 1285–1321; methods lines 2095–2110; abstract lines 274–284. Severity: major interpretation/wording issue.**

The Methods define the response as maximum absolute log-fold change, \(\max|\log_2\mathrm{FC}|\), over four stationary contrasts (around lines 2046–2061 and 2100–2110). That outcome discards sign. A positive correlation with it supports an association with *response magnitude*, not transcriptional induction. Yet the abstract and Results call the finding “transcriptional induction,” and the regulon discussion says “induction prices the option set.” The later 2×2 section explicitly notes that signed stress responses flip sign and says the metric tracks magnitude, not direction (lines 1727–1730). These statements cannot all be used as if they describe a signed induction outcome.

**Required repair:** either (a) consistently describe the primary result as an association with absolute expression-response magnitude, or (b) define a signed, biologically directed response and rerun/report that analysis separately. Show how the four contrasts were oriented, how maxima were selected, and whether the same genes/conditions were used for each claim. Do not call a magnitude-only statistic “induction.”

### 5. Resolve the platform/class contradiction and narrow “prediction” language
**Lines 1310–1321 versus 1716–1730; abstract lines 276–284. Severity: major internal inconsistency.**

Section 5.3 says the PRECISE RNA-seq carbon-switch result is null and concludes the association is “specific to the carbon-exhaustion class and the platform-matched design” (1314–1321). Section 5.9 presents a 2×2 comparison and concludes it is “neither platform-specific nor carbon-class-specific” (1727–1730), using a different geometric predictor/response construction. The text does not explain why these analyses differ or which design supports the general claim.

The core result is an in-sample gene-wise association, not an out-of-sample prediction assessment. “Predicts” may be used descriptively, but the paper should not imply validated predictive performance without a held-out condition/cohort or a predeclared prediction test.

**Required repair:** add a compact reconciliation table specifying, for every arm: predictor (\(\kappa^\mu\) or \(\kappa\)), response transform, platform, contrast/conditions, panel, n, correlation, uncertainty, and whether it is a replication or sensitivity analysis. Then state the narrowest conclusion supported by the full table. Replace “predicts” with “is associated with” where appropriate, or add genuine held-out validation.

### 6. Correct the dual-gradient formula in the dual-face proof
**Primal/dual setup lines 2336–2348; proof of Proposition 2.3 lines 2460–2499. Severity: major proof error.**

The stated dual uses equality multiplier \(y\) and bound multipliers \(w^+,w^-\), with objective \(u(\theta)^\top w^+-\ell(\theta)^\top w^-\). If \(u=u_0+U\theta\) and \(\ell=\ell_0+L\theta\), the gradient of the primal value on a fixed dual basis is \(U^\top w^+-L^\top w^-\); the gradient of \(-\Phi\) is its negative. But lines 2469–2471 identify \(\nabla C_i=-U^\top y_i\), and lines 2490–2498 map the dual face through \(U^\top y\). In the dual defined earlier, \(y\) is the equality multiplier, not the vector of bound prices; the lower-bound parameter contribution is omitted as well. The proposition may be recoverable with a different general RHS parameterization and carefully defined multiplier map, but it is not proved as written.

**Required repair:** define a single RHS parameter map and the corresponding dual multiplier vector, derive the gradient by differentiating the displayed dual objective, and rewrite the optimal-face image formula—including lower bounds and signs. Recheck the toy-LP numerical verification against the corrected formula.

## Additional mathematical and proof issues

### 7. Total-variation convergence is incorrectly extended to the flux metric
**Lines 2180–2188 and 555–566; proof lines 2620–2650. Severity: major theorem-to-application gap.**

The refinement theorem correctly notes that total variation can fail to converge in multiple dimensions and that a one-signed one-dimensional scalar measure has a special telescoping argument. It then says that this is the regime of both the value function and \(\kappa^\mu\). A value function restricted to a line is concave under the stated LP assumptions; the vector flux selection generally is not one-signed. Its component Hessian measures can change sign, and the normed aggregate used in \(\kappa^\mu\) does not inherit the scalar concavity argument. The theorem therefore does not, as written, establish the asserted resolution independence of the empirical flux metric.

**Repair:** prove a separate stability theorem for the exact pathwise flux-jump functional, under stated assumptions, or present the 4×/8× agreement only as a numerical observation and avoid saying it follows “exactly” from Theorem B′(iv).

### 8. State the scope of the reconstruction theorem more narrowly
**Theorem B′(iv), lines 2189–2198; proof lines 2888–2956. Severity: moderate-to-major.**

The theorem promises strong \(L^1\) reconstruction on “structured complexes.” The proof’s exactness argument is for a translation-invariant structured right-triangle lattice (the special per-cell atom sum in the preceding remark), then says that unstructured complexes require a discrete-duality pairing but does not prove that general result. Either define “structured” to mean exactly the class proved and state its boundary/periodicity assumptions, or supply the general discrete-duality theorem and assumptions. The section’s “no-mass-loss” phrasing should not be read as total-variation convergence of the original atomic measures.

### 9. The OR/GPR concavity claims need tighter assumptions and proof
**Proposition 2.1 and proof, especially lines 2376–2407. Severity: moderate.**

The AND-only argument is plausible for upper-capacity constraints expressed as intersections of affine inequalities. The OR discussion moves from max-type capacities to the broad assertion that the resulting value is a maximum of finitely many concave piecewise-affine functions, without deriving that representation for the stated LP/GPR construction. A maximum of concave functions is generally not concave, and the branch-selection argument needs to be specified. Also make clear that the toy \(\max(\theta_1,\theta_2)\) example is a counterexample under a particular capacity/objective setup, not a universal characterization of all OR rules.

### 10. The lexicographic engine and theorem use different optimization problems
**Methods lines 1999–2035; Lemma proof lines 2772–2798. Severity: moderate-to-major.**

The Methods use finite relaxations \(\varepsilon_\mu=\varepsilon_s=10^{-9}\), while the proof treats exact sequential optimization over exact optimal faces. A relaxed stage-2/3 problem is not literally the exact lexicographic selector in the theorem. Also, the proof says the fixed seed realizes a generic stage-3 weight vector (2788–2796); probability one for a random draw does not establish that a particular fixed seed is outside every exceptional hyperplane. The proof further presents coordinate-pinning as an unconditional completion, but the empirical engine is weighted stage 3.

**Repair:** distinguish the ideal exact selector (used in theory) from the tolerance-based numerical implementation; quantify numerical deviation and verify uniqueness/continuity for the actual fixed weights, or adopt a deterministic completion with a proof matching the implemented solver. Report solver/version, feasibility tolerances, and the exact weight vector or a reproducible seed-generation method.

### 11. “Atomic” measure terminology and dimensional conventions
**Lines 472–513; theorem B′ lines 2167–2170. Severity: moderate.**

The Hessian measure in \(p>1\) is concentrated on codimension-one facets and is generally diffuse with respect to surface measure along each facet; “atomic” is natural for one-dimensional breakpoint measures but potentially misleading in higher dimension. The proof uses “facet measure” and “atom” interchangeably. Use “crease/facet measure” for the general object and reserve “atom” for point masses (or explicitly define the facet-normalized convention). Also distinguish the output-by-parameter-by-parameter Hessian tensor from a matrix-valued measure.

### 12. General value-function proof should avoid relying on finitely many dual vertices without qualification
**Lines 2336–2352. Severity: moderate proof-presentation issue.**

The dual has a free equality multiplier and can have lineality; “the optimum is attained at one of its finitely many vertices” is not automatic as phrased. A standard polyhedral value-function theorem or a quotient/recession-cone argument would avoid this gap. State the parameter domain on which feasibility and boundedness hold and make the finite-piece argument precise.

## Empirical and biological audit

### 13. The protein-layer null does not establish translational buffering or exclude protein-state memory
**Lines 1732–1765, 1884–1917, and Limitations lines 1920 onward. Severity: major interpretation issue.**

The manuscript reports a weak protein-change correlation (including \(r=-0.083\), n=366) and contrasts it with a transcript correlation. That is evidence of a measured dissociation, but a nonsignificant/weak correlation is not an equivalence test and does not prove no propagation through translation. The report gives no confidence interval or power/equivalence bound for the key null. Protein abundance is also not protein activity: modifications, localization, complex assembly, enzyme saturation, and turnover are not ruled out by abundance measurements. The inference that enzyme abundance is “quantitatively excluded” as the carrier of memory is stronger than the reported cross-gene correlation permits.

**Repair:** provide confidence intervals and an equivalence margin for the protein null; state the exact datasets, matching and normalization; separate abundance level from within-condition change; and recast buffering as one compatible hypothesis. Avoid “decisive,” “vanishes entirely,” and “must” unless supported by stronger tests.

### 14. The reported gene-level p-values may overstate independent evidence
**Methods lines 2095–2125; empirical analyses lines 1289–1303 and 1340–1442. Severity: moderate.**

Pearson analytical p-values treat genes as independent observations, but genes are clustered by operon, regulon, shared GPR complexes, and expression modules—the paper itself emphasizes these dependencies. Partial correlation only adjusts for the baseline expression covariate. This does not invalidate the effect-size estimate, but nominal gene-level p-values can be too small under dependence. Top-quartile regulon/operon tests also need a clearly justified background and controls for baseline expression, gene detectability, and operon membership.

**Repair:** report effect-size confidence intervals; add block/cluster permutation or bootstrap at operon (and, where feasible, regulon/module) level; state how tied/zero \(\kappa^\mu\) genes are handled; and provide sensitivity analyses with expression-matched genes. Treat the current p-values as nominal unless the dependence is addressed.

### 15. Clarify the M3D/PRECISE/GSE64021/proteomics provenance
**Methods lines 2036–2078; Sections 5.3 and 5.9–5.11, lines 1310–1321 and 1716–1765; bibliography entry `barrett2013`. Severity: moderate, potentially major if the matching is wrong.**

The text cites Barrett et al. (2013), which is a GEO database-update reference, as the citation attached to GSE64021; that is not a dataset-specific citation. The NCBI GEO record for GSE64021 identifies it as “Antisense transcription and its roles in response to environmental changes in *E. coli* K12,” with high-throughput RNA-seq/non-coding RNA profiling and carbon-starvation sampling; its record is at [NCBI GEO GSE64021](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE64021). The paper also attributes quantitative proteomics to this time course, but does not give the mass-spectrometry accession or explain which protein samples/contrasts produce the reported n=169–429 and matched n=799 values. The GEO record indicates a separate proteomics deposition, so the exact data accession and mapping should be explicit.

**Repair:** cite the study/data record and the proteomics repository/accession directly; list sample IDs, time points, replicates, protein-to-gene mapping, normalization, and matched-pair construction. Make clear which claims use Schmidt et al. (2016), which use the starvation time course, and how “same genes” versus “matched conditions” is defined.

### 16. Operational event detection needs an explicit, auditable specification
**Lines 932–1000 and 2046–2130. Severity: moderate.**

The text acknowledges a sub-threshold kink in the eno sweep and calls events operational, which is good. But the event-detection tolerances, grid/anchor schedule, tie criteria, event-merging rules, path parameterization, and sensitivity of the 93.4–100.0% concentration range to those choices should be stated together and connected to the scripts/artifacts. The theorem is about exact polyhedral creases; the computational event proxy is finite-resolution and thresholded. Do not present a near-100% proxy result as direct verification of the exact theorem without making that distinction explicit.

## Section-by-section line notes

- **Lines 1–260 (source preamble/comments):** remove or greatly shorten the accumulated revision ledger before submission. It refers to earlier venues (JTB/BMB), prior versions, internal audits, AI-generated prose files, and a v26 deposited ZIP while the source is v22. These comments are not printed, but they make the submission source hard to audit and expose irrelevant drafting history. Keep only build notes needed by a coauthor.
- **Lines 264–292 (abstract):** soften “true curvature” to “distributional Hessian under the declared flux selection”; use “response magnitude” unless a signed induction response is analyzed; do not infer post-translational memory from the present comparison; reconcile the platform-specific statement with Section 5.9. “Predictive foundation” is broader than the validation shown.
- **Lines 303–432 (Introduction):** good accessible motivation, but distinguish established parametric-LP facts from the paper’s empirical operationalization. “True curvature” is selection-dependent for the flux map; make that qualifier prominent at first use. “Predicts” in the overview should match the actual validation design.
- **Lines 434–930 (definitions/value layer/example):** the hand-checkable example is useful. Fix the measure convention and path restriction before using the metric; separate the valid coupling formula from the stronger event classification. Make the signed Hessian of \(\Phi\) versus the PSD Hessian of \(-\Phi\) consistently explicit.
- **Lines 932–1230 (computational validation):** useful breadth, but separate static pFBA geometry from L1-MOMA dynamics. The 66% cycle result and construction-order rule require the state-update protocol and a clear definition of what counts as the same genotype’s endpoint. The predictor should be a pathwise jump functional, not an unqualified ambient facet mass.
- **Lines 1242–1467 (transcription/regulon association):** report magnitude versus direction consistently. Add uncertainty and dependence-aware inference. The “induction-specific” claim should be supported by signed response data, not only a maximum absolute fold change. Distinguish the 424-gene nonzero-predictor analysis from the 433-gene measured-response panel each time.
- **Lines 1469–1765 (path/tie-break/platform/protein robustness):** strong design intent, but make each comparison’s response, predictor, panel, and platform explicit. Resolve the contradiction between 5.3 and 5.9. The four tie-break variants support robustness within the tested protocol family, not general invariance. Report uncertainty/equivalence bounds for the protein-layer null.
- **Lines 1768–1995 (Discussion):** separate direct results, mechanistic hypotheses, and future predictions. The MCA analogy should be described as an analogy rather than an “exact” correspondence unless the terms are mapped rigorously. Reframe the memory conclusion as a testable hypothesis, not a deduction forced by the protein correlation.
- **Lines 1996–2141 (Methods):** provide the exact solver/package versions, full data accessions, code commit, and commands; reconcile exact lexicographic theory with finite tolerances. Explain max-absolute response, gene/operon dependence, multiple-testing families, and confidence intervals. A claimed 372-check suite is not independently verifiable from the manuscript ZIP alone.
- **Lines 2145–2324 (appendix bridge):** distinguish results proved for smooth interpolants on a specified mesh from conjectures about parametric-LP sequences. Narrow the one-signed TV statement and the “loop scaling” interpretation. State exactly what the bounded-Lipschitz/transport distance compares and how the random panels are sampled.
- **Lines 2325–2956 (proofs):** correct the dual-face gradient; repair the visibility proof; reconcile the numerical solver tolerances with the exact lexicographic lemma; narrow the structured-mesh theorem to what is actually proved. Check the vector/tensor notation throughout.
- **Lines 2958–2998 (back matter):** the statements are present. Give a versioned code/data snapshot or commit alongside the mutable GitHub URL and include exact dataset accessions. The reviewed ZIP itself does not contain the result artifacts/scripts needed to reproduce the numerical claims.

## Package and citation checks

1. **Internal references:** no unresolved `\ref`/`\eqref` targets or citation keys were found; all six `\includegraphics` targets exist in the ZIP.
2. **Build:** not compiled here because no `pdflatex`, `latexmk`, `tectonic`, or equivalent TeX engine was installed. The README says to run `pdflatex` twice; an actual clean build should be part of the release check.
3. **Archive identity:** the reviewed `submission_main_dam_v22.zip` has MD5 `04d10994cded754c13b3869452618ddf`. The Zenodo record named in the paper currently lists `submission_main_dam.zip` with MD5 `8e7e367183a8f84493e65796bc7ebad4`. The source header itself says the deposit is a v26 package. These may intentionally be different revisions, but the authoritative manuscript/code mapping should be explicit (version, date, commit/DOI, and checksum).
4. **References:** citation keys resolve, but the GSE64021 citations should not rely on Barrett et al. (2013), a general GEO database citation, as the dataset provenance. Add the dataset-specific source and the proteomics accession(s).

## Recommended revision sequence

1. Rewrite Definition 2.1 and \(\kappa^\mu\) with a mathematically explicit pathwise jump formula and fixed norm/normalization.
2. Keep the value–flux contraction theorem; remove or prove the stronger “unique-side optima imply objective-moving” and “invisible iff positive-dimensional optimal face” statements.
3. Separate MOMA history dependence from static FBA curvature; revise abstract and Discussion memory claims accordingly.
4. Recast the primary transcript result as a magnitude association or rerun signed induction analyses; reconcile Sections 5.3 and 5.9 in a single comparison table.
5. Correct the dual-face derivation and reconcile exact lexicographic theory with numerical tolerances/weight uniqueness.
6. Add dependence-aware uncertainty, protein-null equivalence bounds, and exact sample/data provenance.
7. Narrow the total-variation/reconstruction claims to the assumptions actually proved; rerun the reported stability analysis under the corrected metric.
8. Freeze and identify the exact source/code/data release; compile the package cleanly and update the README/version notes.

**Bottom line:** the manuscript’s central observation may be worth pursuing, but the current draft conflates a well-defined distributional Hessian with an incompletely specified path statistic, then uses that statistic to support stronger causal, memory, and prediction language than the presented designs warrant. Resolving the first four findings should precede stylistic polishing.