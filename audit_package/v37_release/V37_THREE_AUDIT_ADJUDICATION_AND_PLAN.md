# Joint adjudication of the three v37 audits

**Status:** adjudication plus staged implementation plan. The first high-priority correction—residual-aware value–flux coupling with a V6 residual audit—has now been implemented in the current working manuscript and independently checked against retained artifacts. The report itself records the adjudication; later open issues are not represented as resolved.  
**Purpose:** resolve agreement and disagreement across the three supplied audits without treating a text-only critique, an unlocated script, or a reported numerical check as if it were independently reproduced here.

## 1. Source/version control and evidence boundary

The three linked audit files are present on repository `main` at commit `235f9b26994c0e89a1b1547b4e8173b58906cf42`:

- [Main mathematical/statistical audit](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/235f9b26994c0e89a1b1547b4e8173b58906cf42/external_audits/4th%20wave/audit_report_main_v37.md)
- [Text-only v37 audit](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/235f9b26994c0e89a1b1547b4e8173b58906/external_audits/4th%20wave/v37%20audit.txt)
- [Composite v37 audit 2](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/235f9b26994c0e89a1b1547b4e8173b58906/external_audits/4th%20wave/v37%20audit%202.txt)

The audits appear to target the older main-tree manuscript `arena agent main workspace/audit_package/journal_manuscript_v37_audit_implemented.tex` (Git blob `9bc7d487d97291c82249904f1a26b075e1436cce`, 189,644 bytes). The current working manuscript is **not byte-identical**: `/home/user/audit_package/journal_manuscript_v37_audit_implemented.tex` is 200,978 bytes, SHA-256 `63c39d426b54f10f13c6868912405a1ac05ba5d3f1eddd0fbf5fa6c9d6959d95`; it contains later multiplicity and scope clarifications. The external critiques still apply to many passages, but their line numbers and a few claims must be checked against this current source before editing.

The positive audit reports extensive independent calculations, but its auxiliary scripts (`audit_v37_stats*.py`, `audit_v37_mesh2.py`, `audit_v37_seclaw*.py`, `audit_v37_tv_*.py`, etc.) are not present in this workspace. I therefore treat its reported recomputations as **valuable corroborating evidence, not locally reproduced results**. The two other audits explicitly describe themselves as text-only. Current local validation remains limited: the structural/build-input checks passed and the targeted v37 verifier passed 20/20; the requested v37-specific 372-check suite has not been run.

## 2. Executive adjudication

The audits jointly support a credible, narrower paper: a mathematical treatment of distinct value, selected-flux, and pathwise objects; a correct symmetric path/map event identity; a documented path-design effect on a particular selected-flux trajectory; and a positive within-panel association that the current controls do not distinguish from a maximum-flux/sensitivity ranking. They do **not** justify presenting the reference-path association as evidence of active-set curvature, causal rerouting, or an established biological mechanism.

The highest-priority risks are not all equally severe:

1. **Confirmed pointwise distinction, now directly tested on V6:** exact first-stage value and tolerance-selected biomass differ by the declared `1e-9` band at all 57 path points and all 18 vertices in the 16-triangle certificate. Their residual is constant to numerical precision across those triangles, so the pointwise identity is false but the distributional Hessian coupling is supported on that audited domain, conditional on its numerical affine-map certificate. Continuity alone does not repair the pointwise identity.
2. **Resolved for the ideal exact LP selector:** a Hoffman-bound induction proves continuity for the fixed-matrix, fixed-objective, continuous-RHS multi-stage formulation under nonempty compact fibers and final-stage uniqueness. The example’s parameter-dependent objective is explicitly outside those hypotheses. Equivalence of finite-tolerance solver output to the exact selector remains conditional.
3. **Confirmed scope gap:** the raw cell-reconstruction proof establishes a particular right-triangle lattice/assignment, not every translation-invariant or “structured” complex.
4. **Unproved as written:** signed weak convergence of the polyhedral angle-defect measure needs orientation/multiplicity and precise geometric hypotheses. The smooth graph density formula itself is correct in dimension two.
5. **Direct proof correction needed:** the localized total-variation estimate is global as proved; the current “on unions of cells” wording overstates the local bound.
6. **Resolved denominator conflation:** the `rho=0.07, p=0.3755, q=0.3755` overlap/order test uses all 160 genotype pairs and reproduces from pinned raw data. The 66-pair denominator belongs to a distinct order-rule test; see Section H and `V37_66_PAIR_COUNT_ADJUDICATION.txt`.
7. **Unverified supplemental claim:** the generic-smooth-map TV ratio range `3.6–4.4` lacks the probe specification and executable source in this workspace. It is suspect under the stated per-cell convention, but should not be declared mathematically impossible at an unspecified finite mesh without the experiment definition.
8. **Release blocker:** the number-to-artifact crosswalk and full frozen-source suite remain incomplete.

## 3. Adjudication matrix

### A. Exact value versus tolerance-selected biomass — **accept; highest priority**

**Competing claims.** One audit correctly notes that the theorem assumes `Phi(theta)=c^T v*(theta)`, while the Methods engine permits a positive first-stage loss and a further tie-break tolerance. Another audit incorrectly suggests that continuity of `v*` makes this identity hold. It does not: continuity is unrelated to attainment of the exact first-stage optimum by the later-stage selected point.

**Adjudication.** The pointwise distinction is now verified for the retained V6 analysis. I added `audit_v37_value_selected_biomass.py`, which independently re-solves the stage-1 flux LP at all 57 stored path points from the pinned iJO1366 model. The independent optima agree with the stored stage-1 values within `2.57e-14`; the selected biomass is lower by `9.99974e-10` to `1.00001e-9`, i.e. the declared absolute hybrid band (all `mu*<1`). The same check on all 18 unique vertices covering the 16-triangle global certificate finds a gap of `1e-9` within `2.73e-17`; each triangle’s vertex gap spread is at most `2.78e-17`. The sampled path residual’s largest second difference is `4.46e-14`.

Thus `Phi(theta)=c^T v*(theta)` is **false pointwise** for this engine output. Define `Phi_tilde(theta)=c^T v*(theta)` and `e(theta)=Phi(theta)-Phi_tilde(theta)`. Then

`D^2 Phi = sum_r c_r D^2 v*_r + D^2 e`.

The current numerical certificate supports `e≈1e-9` constant on the audited 16-triangle domain: both stage-1 value and selected stage-3 map are certified affine per triangle, and their residual agrees at every triangle vertex. Conditional on the certificate’s floating-point premises, this gives `D^2e=0` in the domain, so the Hessian/path-slope coupling survives there even though the pointwise identity does not. This is stronger and more precise than either claiming exact equality or retracting all coupling results. It is still numerical, not an exact-rational proof over the full model.

**Steelman / consequence.** The `1e-9` discrepancy is exactly the declared slack, not an uncontrolled modeling error; for the examined iJO1366 domain it shifts biomass by a constant and does not alter the reported value kinks or Hessian coupling to numerical tolerance. The pathwise flux-score results also do not depend on the value–flux theorem. General claims and other model/protocol applications remain conditional until their residual behavior is checked.

**Next work.** Preserve the distinction in the theorem and Methods; state that the V6 pointwise gap equals the band while its residual Hessian is numerically zero on the certified domain. Check any other claimed applications separately. Do not use the V6 result to imply exact equality outside this domain or under other solver/tolerance protocols.

### B. Continuity, boundary matching, and the discontinuity example — **resolved for the exact fixed-matrix LP; numerical implementation remains conditional**

**Competing claims.** The manuscript says unique, piecewise-affine selection need not be continuous and uses a selector maximizing `theta*x`; the two critical audits correctly observe that the objective itself depends on `theta`, while the proposition assumes fixed objectives and parameter dependence in the right-hand side. A further audit suggests that fixed constraint matrices plus continuous right-hand sides, compact nonempty fibers, and all-stage uniqueness may imply continuity by Hoffman error bounds.

**Adjudication.** The example is not a counterexample to the fixed-objective proposition because its first-stage objective depends on `theta`. The fixed-matrix induction is now proved in the manuscript: for nonempty compact polyhedral fibers with a fixed constraint matrix and continuous (piecewise-affine) right-hand sides, Hoffman’s bound controls the Hausdorff distance by the RHS difference. Fixed-objective value functions are therefore continuous. Appending exact optimal-value equalities or continuous piecewise-affine tolerance bands preserves the fixed-matrix/continuous-RHS form after a finite branch refinement. Induction gives continuity of each stage’s feasible correspondence and value; the final unique optimizer is continuous by Berge’s maximum theorem. Finite multiparametric-LP chambers yield piecewise affinity, and cross-face formula matching follows from continuity rather than being an independent hypothesis. The parameter-dependent-objective example is retained only as a scope warning.

**Remaining qualification.** This proves continuity for the ideal exact parametric LP selector under the stated hypotheses. It does not prove that a finite-tolerance floating-point solver returns that exact selector at every parameter. The local V6 primal-dual evidence supports that correspondence only conditionally on its numerical certificate premises; full-domain numerical equivalence and uniqueness remain open.

### C. Piecewise-affine value function and dual-vertex proof — **resolved by a lineality-safe projection**

The opposing audit was correct that the full dual feasible set includes a free equality multiplier `y` and may contain lineality; it cannot simply be said to have vertices. The manuscript now projects the dual polyhedron onto the nonnegative bound multipliers `(w+,w-)`. This projection is a polyhedron, is contained in the nonnegative orthant, and is therefore pointed. It is independent of `theta`, while its defining equality retains the objective vector `c`. For a finite dual optimum, a pointed polyhedron has an optimal vertex, and the projected polyhedron has only finitely many vertices. Thus the value is the pointwise minimum of finitely many affine functions, giving concavity, continuity, and piecewise affinity. This repairs the proof without assuming the full dual has vertices.

### D. Cell reconstruction — **scope narrowed; localized TV bound corrected**

The exact right-triangle-lattice atom sum is algebraically consistent. But translation invariance, homogeneity, and linearity alone only imply a linear operator on Hessian matrices; they do not imply that operator is the identity. The alternating-interval one-dimensional example remains a warning against a broad pattern-independent theorem.

**Adjudication and repair.** The manuscript now confines the raw strong-$L^1$ theorem to the uniform right-triangle lattice in two dimensions, with the exact diagonal/vertical/horizontal facet assignment, cells whose stencils lie inside the domain, and local convergence on compact interior sets. Other periodic patterns require the explicit quadratic-consistency identity `S_C(q_H)=|C|H` for every symmetric `H`, plus the shape/remainder conditions; general meshes require a corrected dual-diamond reconstruction. The localized reconstruction's TV contraction is now stated on the preimage of each union of cells, `|widehat_mu_h|(E) <= |mu_h|(pi_h^{-1}(E))`, rather than incorrectly comparing local mass on the same region. This follows directly by summing `||A_C|| <= |mu_h|(pi_h^{-1}(C))`; global TV contraction and total matrix-mass preservation remain valid. A matching smoothing result remains separately scoped.

### E. Signed angle-defect convergence — **resolved under explicit secant-mesh hypotheses; unsupported probe claim removed**

The formula `K sqrt(1+|grad u|^2) = det(D^2u)/(1+|grad u|^2)^(3/2)` is dimensionally and algebraically correct for signed Gaussian curvature. The objection about saddles is valid: an unsigned spherical image cannot establish convergence of a signed curvature measure. The manuscript now uses signed angle defects and the signed intrinsic curvature measure.

**Adjudication and repair.** Cheeger–Müller–Schrader, Theorem 5.1, proves measure convergence for uniformly fat piecewise-flat approximations of smooth Riemannian manifolds, and its text expressly allows Euclidean secant approximations. A lifted triangulation of a smooth graph with uniformly positive fatness and mesh tending to zero falls under that setup. The proposition now states C3 regularity, secant construction, uniform fatness, mesh refinement, and interior test-function/boundary scope; its proof invokes the signed curvature-measure theorem and derives the graph-area/sec factor from the metric. It no longer uses the unsupported absolute-Jacobian/unsigned-normal-fan argument. The claimed 13-probe “machine-verified to 0.0%” illustration was removed from the theorem/proof because its inputs were not located; it is not needed for the analytic identity.

### F. TV counterexample and “generic smooth maps 3.6–4.4” — **quadratic bound confirmed; numerical range reproduced and narrowed**

For the stated quadratic per-cell formula, direct triangle inequalities give `|a-b|+|c-b|+4|b| <= 3(|a|+|c|+2|b|)`, with equality for the pure cross term `a=c=0, b!=0`. Thus the quadratic ratio is at most 3, while the exact `xy` limit 3 and convex example 1.4 are coherent.

**Adjudication.** The pinned repository source and data were located at commit `c796b8907a00f36f4e951e5ce749a48ad583b92a`: `scripts/theoremB_stress_test.py` and `download/theoremB_stress/bt_results.json`. Rerunning BT6 (redirecting only its hard-coded output path) reproduced all 10 aligned/jittered entrywise-TV ratios. For the single test function `u=sin(pi x)sin(pi y)+0.3(x^2+y^2)` on `[0,1]^2`, the five aligned meshes `n=16..256` give ratios `3.6222..3.7338`; the `0.22h`-jittered family gives `4.1913..4.3914`. The denominator is a `1201x1201` grid-quadrature estimate of the smooth entrywise norm. Thus the earlier 3.6–4.4 envelope is numerically accurate for this finite battery, but the phrase “generic smooth maps” overstated its scope. The manuscript now reports it only as this finite single-function/two-mesh-family observation, not as a generic or asymptotic interval. Code, input JSON, rerun script, and output log are retained in the audit package.

### G. Flat/KR norm proof and finite-difference endpoints — **repaired with local scope and endpoint-complete hypotheses**

The manuscript now defines a local bounded-Lipschitz/KR seminorm on tests supported in each compact `K` strictly inside `Omega`. The proof uses Arzelà–Ascoli to obtain a finite uniform net, mollifies each net function to a smooth compactly supported test in a slightly larger interior set, and uses the uniform total-mass bound to control approximation and net errors. Thus it proves local KR convergence without assuming boundary tightness; no global closure claim is made. It states no `W_1` equivalence.

The sum-form finite-difference identity now counts only events in `[t_1,t_{N-1}]`, so both neighboring stencils occur in the sum. Events in the endpoint cells require one ghost sample beyond each endpoint. The path-affine-between-events and nonoverlapping-stencil hypotheses are stated. The proof still distinguishes total event variation, the peak statistic, and the ambient Hessian norm.

### H. Numeric/statistical inconsistency D1 — **resolved; the audit conflated two pair sets**

The source has two distinct construction-order analyses. The order-rule association uses the 66 eligible asymmetric pairs and yields `rho=0.4416836`, `p=0.0002051823`; its sign test is 59/66. The footprint-overlap versus order-asymmetry test instead uses all 160 genotype pairs. From the pinned raw `m3_path.csv` and `m3_pairs.csv` (source commit `c796b8907a00f36f4e951e5ce749a48ad583b92a`), the original script's merge, zero-fill convention (there are no missing J_dR values), and SciPy average-rank Spearman calculation reproduce `rho=0.070529508914651`, `p=0.3754855917147633` for both `chi` and `|h_loop_asym|` versus `J_dR`. Thus the reported `p=0.3755` is compatible with `n=160`; the apparent mismatch came from attributing the 66-pair count from the separate order-rule test to this test. The three-test BH family retains `q=0.3754856` for this comparison. The manuscript now explicitly says “all 160 genotype pairs.” Raw inputs and hashes are in `multiplicity_inputs/m1_m3/`; the source script and output JSON are retained under `multiplicity_inputs/`.

### I. Empirical interpretation and statistics — **partly implemented; strengthen, do not erase the reported association**

The current source already reports the high `rho_S=0.99993` score/max-flux concordance, weak flexible-rank increment, within-panel scope, operon resampling, cross-platform heterogeneity, and iJO1366 low event-mass fraction. These are strengths. Several conclusions still need to be moved next to the headline result and softened:

- On the audited domain, a common affine flux map implies path second differences come from the chosen path tangents. If oxygen sensitivity is merely negligible rather than exactly zero, describe the one-coordinate factorization as approximate. Define the score there as a **path-corner-weighted affine flux sensitivity**, with the path multiplier, eight anchors, parameterization, tangent jumps, and Jacobian available for reproduction.
- The near-rank-equivalence to maximum associated flux is empirical; it does not prove a biological flux-mediated mechanism, and a nonsignificant flexible-control increment is not proof of exactly zero independent effect. Preserve the paper’s “does not establish incremental information” language; put it beside the primary correlation in the Abstract/Introduction/Discussion.
- **M3D stationary-exhaustion construction now reconstructed:** the response is the max absolute contrast over T135/T330/T480/T720; each timepoint uses two chips against a shared five-chip glucose reference, with all four contrasts present for all 424 score-positive genes. The stored maximum reproduces to <9e-16. Post-hoc mean/median absolute alternatives retain positive associations (r=0.355/0.362, operon-cluster bootstrap CIs [0.239,0.466]/[0.249,0.475]); signed T720 is negative (r=-0.277, CI [-0.399,-0.146]). These are exploratory construction sensitivities, not confirmatory outcomes; response magnitude loses time-specific direction. See `V37_M3D_RESPONSE_AGGREGATION_AUDIT.json`. Broader response-bias analyses across other outcomes and dependence structures remain open.
- **Partly adjudicated, inferential gap remains:** leave-one-TRN-regulator-out (31 groups, at least 8 panel genes) correlations stay positive but range from `r=0.169` to `0.414`; the low end removes the broad RpoD target set (274/424 genes). Leave-one-iModulon-out (8 eligible groups) gives `r=0.370–0.403`. These are influence checks, not cluster-robust intervals. Overlapping TRN/iModulon memberships put 361/424 genes in one connected component, so a simple non-overlapping cluster bootstrap is uninformative. The manuscript now preserves this limitation; appropriate dependence-aware uncertainty remains open.
- **Flux/subsystem common-support check completed, but it is underpowered:** matching top-quartile versus lower-score genes by modal associated-reaction subsystem and two broad bins of the model-derived P0 maximum-flux feature matched only 19 of 110 top-quartile genes. Finer bins left at most two pairs. In the 19 pairs, CRP membership is 4/19 versus 2/19; no inferential test/CI is warranted. This does not establish flux- or subsystem-independent enrichment; keep regulon and branch-point results descriptive and avoid mechanistic “walls”/“conserved chemistry” claims. Flux-coupling controls beyond this matched overlap diagnostic remain open.
- The M1 event detector is operational. Concentration of second differences at its event markers is a useful implementation diagnostic, but AUC/Mann–Whitney p-values are not independent evidence of biological curvature when event status and response are structurally linked and points within a sweep are dependent. Emphasize off-event residuals/noise-floor behavior and disclose the detector threshold, grid, and event rule.
- Keep the iJO1366 result distinct: its `0.00995` event-mass fraction sits on a near-noise total. The fraction alone is unstable and neither confirms nor cleanly falsifies the iML1515 event-concentration pattern. **Eno threshold sensitivity is now reproduced:** at the primary material threshold `1e-6`, 20 events capture 93.4488% of D2; at the pre-existing `1e-5` robustness threshold, event count remains 20 but markers shift to the two dominant previously off-event centers and capture 99.9996%; at `1e-7`, 21 events still leave that block off-event. This supports an operational, threshold-sensitive marker-location explanation, but the event sets are non-nested and it is not evidence of a biological event or threshold-invariant detection. See `V37_ENO_THRESHOLD_SENSITIVITY_RUN.txt` and its pinned-input script.
- The exchange/internal split repeats in knockdown sweeps, which is evidence against a purely uptake-bound artifact; it still does not prove a conserved biological mechanism. Replace “the interface is flat” with scope-limited counts/shares and distinguish model structure from cross-species conservation.
- Rename displacement-based M3 quantities so they are not mistaken for Hessian/path curvature. Treat sequential MOMA non-return as a protocol property; keep biological memory only as explicitly speculative or remove it.
- Do not turn heterogeneous M3D/GSE/PRECISE results into a platform effect. Baseline protein abundance and protein-change analyses are different; weak change correlations are not equivalence tests and do not establish buffering.

### J. GPR, semiconvexity, Monge–Ampère, and terminology — **mostly scope/wording, with one nuance**

The fixed-parameter optimization with an OR-derived capacity is still an LP at each fixed parameter value. The nuance is that `max`-type GPR bounds are not affine in the parameter vector, so the standard affine-RHS concavity theorem does not apply globally. Do not say “not an LP”; say “not an affine-RHS parametric LP family.” State the single-gene concavity result only on its specified knockdown interval/reference-activity assumptions; `max(t,1)` is not concave on an interval crossing one. For arbitrary mixed GPR trees, state finite-piecewise-affine/continuity assumptions and do not claim concavity without proof.

Add the convex-domain and finite/locally-finite-complex hypotheses to the semiconvexity-collapse proposition. Use “subdifferential polytope/gradient-image polytope” rather than “normal fan” when referring to a gradient image, and state the interior or relative-subgradient convention at domain boundaries. “Atomic curvature measure” is point-mass terminology in one dimension; for `p>1` the Hessian is facet-supported. Prefer “facet-supported Hessian/crease measure,” reserving atoms for 1D breakpoints or vertex-supported Alexandrov mass. Distinguish local Radon finiteness from finite global mass.

### K. Numerical certificate language and release — **accept both audits’ cautions**

The modular-rank calculation is exact only for the specified finite-decimal matrix and conditional on correct active-set selection; floating primal/dual residuals, threshold-selected constraints, objective gaps, and solver agreement remain numerical evidence. Use “numerically certified under the stated residuals/thresholds” for the whole domain result unless every premise is verified exactly. State why endpoint witnesses/interpolation certify each triangle for each tolerance stage and which branches remain fixed. A common affine selected map does not imply an invariant operational active set under degeneracy.

The v37-specific 372-check suite, a complete exact claim-to-artifact crosswalk, all relevant score joins/event ledgers, and a single frozen-input rerun are still absent. The 20 targeted checks are not a substitute. “Machine-verified” must name the checked artifact and property, not imply all manuscript values were rebuilt from one release.

## 4. What the audits do **not** justify

- Do not adopt the composite audit’s overstatements that continuity proves exact value attainment, that a text-only review certifies the full algorithm, or that near-zero protein-change correlations demonstrate a regulatory mechanism. Its own closing comparison flags these as errors/overclaims.
- Do not accept “the main mathematical core is error-free” as a reason to leave theorem-application and appendix-scope gaps untouched. A correct conditional theorem can still be misapplied to the tolerance-relaxed implementation.
- Do not present unverified counter-audit ranges or revised p-values as fact. The BT6 finite range and D1 overlap/order statistic are now reproduced within their exact finite scopes. For the eno detector explanation and response-bias sensitivities, retrieve the actual rows/scripts or downgrade the claim.
- Do not equate operational active-set transitions, selected-map Jacobian creases, value/dual events, path corners, sampled second differences, event total variation, or gene-level maxima.

## 5. Staged implementation plan and gates

### Step 0 — Freeze the review target and evidence map

1. Pin the exact manuscript/source tree and all three audit blobs; record SHA-256/Git blob hashes.
2. Choose the current working source (`63c39d…` SHA-256) as the revision base, not silently the older main manuscript.
3. Build an issue ledger with fields: claim, manuscript locations, each audit’s position, adjudicated status, source artifact/script, required change, severity, owner, and pass criterion.
4. Inventory unavailable external audit scripts and source inputs; do not label their reported runs locally reproduced.

**Gate 0:** all work references one byte-pinned source and all disagreements are captured in the ledger.

### Step 1 — Resolve mathematical statement/proof blockers

1. **Completed for the retained iJO1366 V6 domain:** `audit_v37_value_selected_biomass.py` independently re-solves stage 1 at 57 reference-path points and checks all 18 vertices of the 16-triangle certificate. It confirms a `1e-9` pointwise gap and a constant residual to numerical precision per triangle. The current source now states the residual-corrected theorem and V6-specific qualification; the 46-page PDF rebuilt cleanly. Check other model/protocol applications separately.
2. **Completed for the ideal exact selector:** Hoffman continuity induction covers the fixed-matrix, fixed-objective multi-stage formulation with the declared piecewise-affine tolerance bands. The parameter-dependent-objective example is explicitly scoped outside the proposition. Numerical-solver equivalence remains conditional: the fresh 18-vertex independent GLPK/HiGHS cross-check reproduces growth/pFBA values and the stage-3 tie-break objective/flux to the stated 1e-6 criterion, but stage-3 active-bound masks differ substantially under degeneracy. This supports output agreement for the selected summary quantities on those witnesses, not pointwise equivalence of operational active sets or a domain-wide solver-equivalence theorem.
3. **Completed:** project out free equality multipliers; the nonnegative multiplier projection is pointed and yields a finite affine-minimum representation of the value.
4. **Completed with scope narrowed:** raw strong-$L^1$ reconstruction is limited to the verified right-triangle assignment/interior regime; other patterns require quadratic consistency. The localized TV bound now uses assignment preimages.
5. **Completed with local scope:** KR convergence now has an explicit finite-net/mollification proof on interior compacts, and the finite-difference identity has endpoint-complete event/stencil conditions.
6. **Completed conditionally:** angle-defect convergence now invokes the signed Cheeger–Müller–Schrader measure theorem for uniformly fat secant approximations, with interior scope and graph-area correction explicit; the unsupported 13-probe claim was removed.
7. **Completed with scope narrowed:** the pinned BT6 experiment was rerun and its finite `3.62–4.39` range is retained only for its one named function, norm, grid denominator, and two mesh families.

**Gate 1:** no theorem states more than its proof; unresolved results are explicitly conditional or marked exploratory, not silently retained as general theorems.

### Step 2 — Verify computational definitions and certificates

1. **Fresh local reruns passed:** the independent 16-triangle primal/dual witness audit verified exact tiling, path coverage, all 8 corner triangles, global affine-map agreement and all regions (worst primal row residual `3.85e-13`, stationarity `1.72e-11`, gap `7.69e-10`, cross-complementarity `4.55e-10`). The separately assembled raw-BiGG/GLPK cross-backend check passed its stated 1e-6 selected-output criterion at all 18 vertices. Stage-3 active-bound masks do not match; do not promote this to an active-set or global numerical-solver equivalence claim. These are witness-based floating checks, not exact proofs.
2. Audit all three sequential stages, tolerance branches, uniqueness variables (full split variables versus net flux), and boundary witnesses.
3. Recompute M1 event labels from the stated independent operational detector; publish threshold/grid rule and reaction-level/event-point ledger.
4. **Completed for the Eno marker-sensitivity dispute:** sweep material thresholds from `1e-4` to `1e-8` on the pinned trajectory; confirm archived `1e-6`/`1e-5` masks and CSV event labels; quantify non-nested event-set changes and D2 reclassification. Keep the iJO result separate and contextualize its `0.00995` fraction with its near-noise total as already stated; the fraction remains unstable and is not adjudicated by the Eno rerun.
5. Produce path anchors, one-sided tangents, sampling parameterization, common Jacobian, and path/map peak reconstruction to the reported tolerance.

**Gate 2:** every “certified” or “machine-verified” phrase points to a frozen command, input, output, and numerical/exact status.

### Step 3 — Re-adjudicate empirical and statistical claims

1. **Completed:** recover the M3 path/pair records, distinguish the 66-pair order-rule test from the 160-pair footprint-overlap/order test, and reproduce both raw Spearman results plus the retained three-test BH value.
2. **Completed for the primary M3D stationary-exhaustion endpoint:** reproduce the max-over-four construction, two-chip replicate aggregation, five-chip reference, complete 4/4 contrast availability for 424 genes, per-gene variability, and mean/median/signed-terminal sensitivity. Keep broader cross-outcome response-bias checks open.
3. **Partly completed:** M3D mean/median/signed-terminal response sensitivities and leave-one-TRN/iModulon influence checks are implemented. These do not supply overlap-aware confidence intervals; operon-plus-regulon/iModulon dependence remains unresolved, and the alternatives are post hoc rather than prespecified.
4. **Partly completed:** exploratory modal-subsystem/P0-flux matching found poor common support (19/110 top-quartile genes at the coarsest two-bin design; <=2 pairs with finer bins). The manuscript records this and keeps regulon/branch-point patterns descriptive. Additional flux-coupling controls remain open.
5. Keep BH families explicitly post hoc and preserve approximations for rounded/bound-only p-values; do not upgrade q-values to confirmatory evidence.
6. Rename displacement/MOMA results, moderate the biology, and keep the flux-rank equivalence directly beside the primary association.

**Gate 3:** no causal, active-set-specific, cross-species, buffering, or independent-prediction interpretation exceeds the rerun evidence.

### Step 4 — Implement a clean manuscript revision

Apply only accepted changes from Steps 1–3, with a change log separate from scientific prose. Keep the positive and negative findings; do not erase the primary association or the mathematically correct path decomposition. Remove obsolete revision-history language. Update Abstract, Introduction, Results, Discussion, Methods, theorem statements, supplements, tables, and captions consistently. Recompute any affected p/q values and cross-references rather than editing numbers by hand.

**Gate 4:** independent read-through confirms every disputed claim has a disposition and terminology is consistent across main text/supplement.

### Step 5 — Frozen release and verification

1. Complete the manuscript-number-to-artifact-to-command crosswalk, including appendices, exact joins, certificate inputs, and reaction-level ledgers.
2. Freeze model/data/input hashes, solver/library versions, seeds, environment, and nonredistributable-data retrieval/checksum instructions.
3. Port/define and run the v37-specific 372 checks against that exact frozen package; log all failures, exclusions, and intentional nominal tests.
4. Build from the frozen tree, compare source/PDF hashes, inspect all supplementary tables/figures, and publish/tag only after the release gate passes.

**Gate 5:** a third party can identify which exact claims are reproduced, which remain conditional, and which remain exploratory without relying on the current workspace or unstated external scripts.

## 6. Immediate next action

**Step 0 and the currently accepted Step 1 proof/scope repairs are complete.** The value-function proof now uses a lineality-safe projected-dual argument; the BT6 result is rerun and restricted to its finite setup; and the reconstruction, KR, finite-difference, and signed-curvature claims carry their adjudicated hypotheses. The independent 16-triangle witness check and separate GLPK cross-backend rerun have been refreshed and logged, with the active-mask disagreement preserved as a numerical caveat. The 66-pair rho/p concern is resolved as a sample-count conflation: the order-rule test has 66 pairs, while the overlap/order test has 160 and reproduces the reported p-value. A manuscript clarification and raw-data provenance are recorded. The Eno off-event detector dispute is now also adjudicated from pinned flux/mask data: the residual block moves into the event set at the pre-existing `1e-5` robustness threshold, while lower thresholds show the event labels are non-nested. The primary M3D response construction has now also been reconstructed from the pinned processed matrix: max-over-four timepoints, replicate aggregation, missingness, and post-hoc mean/median/signed-terminal sensitivities are reported without upgrading them to confirmatory evidence. Next prioritize an overlap-aware dependence method beyond leave-one-group-out diagnostics, additional flux-coupling controls, the remaining M3D probe-to-locus/exclusion mapping and exact claim-to-artifact joins, and the v37-specific 372-check suite against frozen inputs. The PRECISE score-to-TRN regulon join is now reproduced from checksummed inputs with row-level outputs; this closes that numerical provenance gap but not annotation-overlap uncertainty. The flux/subsystem matched enrichment attempt is recorded as an underpowered common-support diagnostic; do not treat it as independent confirmation. Do not claim global solver equivalence or a completed release gate.

**External theorem checked for Step 1C:** Cheeger, Müller & Schrader (1984), *On the Curvature of Piecewise Flat Spaces*, especially Theorem 5.1 on signed curvature-measure convergence for uniformly fat approximations and the explicit extension to Euclidean secant approximations: https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-92/issue-3/On-the-curvature-of-piecewise-flat-spaces/cmp/1103940867.pdf
