# Continuation review: genome scan, full-fan scope, and available biological evidence

**Review date:** 2026-12-07 · **Branch:** `arena/c19b87ca-metabolic-curvature-measure`

**Purpose:** answer the four outstanding requests explicitly. This is a scoped progress report, not a claim that the full optimal-set fan, complete proof audit, or confirmatory biological validation is finished.

## 1. Genome-wide screen: historical result versus active refresh versus exact certification

| Run | Observed result | What it does and does not establish |
|---|---|---|
| Historical screen: `companion_v51_work/selector_uniqueness/genome_wide_screen_v51.json` | 1,517/1,517 tasks have `status: ok` and `numerically_unique_stage3: true`; the denominator is one wild-type task plus 1,516 single-gene KOs. Recorded elapsed time is 1,486.714 s. The historical retry note says the `b0116` face LP failed once and 12/12 retries succeeded. | A numerical screen under its chosen two-probe/solver-tolerance rules. Its `numerically_unique_stage3` label is not an exact uniqueness certificate and is not a complete optimal-set fan. |
| Active refresh: `companion_v51_work/selector_uniqueness/refresh_20261207/genome_wide_screen_v51.jsonl` | At the latest check, 988/1,517 JSONL rows were written (65.1%); all 988 have `status: ok`, and none found an alternate witness in the two probes. No error or infeasible row was observed. The parent scan and four workers were still active; the final `.json` was absent. | **Not finished.** No-alternate-found in two probes is not uniqueness. Keep this refresh separate from the historical 1,517/1,517 screen. |
| Exact certification | None for the genome-wide scan. | Neither run certifies exact rational uniqueness of the stage-3 selector or the exact primary-optimal set. |

The refresh has therefore **not** finished at the time of this check. I left it running; the status should be checked again before reporting completion.

## 2. Astra/Sonnet recommendations and the full optimal-set fan

The point-by-point dispositions already recorded in `ADJUDICATED_ASTRA_SONNET_MAIN_MC_IMPROVEMENTS_2026-12-07.md` remain in force. This continuation adds the following decisions and separates implementation from open research:

| Recommendation | Disposition | Current state / reason |
|---|---|---|
| Interpret the P0 sampled score as input-schedule curvature applied to flux sensitivity when the selected map is affine | **Accept, with the algebraic/biological distinction preserved** | Replayed on the frozen 433-gene roster. The maximum absolute difference between the deposited score and the archived Jacobian-plus-schedule reconstruction is `5.89e-11`; the maximum oxygen-schedule contribution bound is `1.16e-11`. This is a model/path identity, not a crease-specific biological effect. Details are in `P0_GLCO2_SENSITIVITY_REANALYSIS_2026-12-07.json`. |
| Retain the triangular-kernel observation formula and phase/noise qualifications | **Accept** | Keep the published raw peak distinct from any signed two-stencil jump estimator. A sampled stencil label is not automatically a distinct LP event. |
| Use a line-integral bridge to ambient Hessian TV | **Accept with scope** | Valid for the stated continuous-PWA scalar field, uniform direction and Lebesgue-offset law, and the stated Frobenius norm. Existing random-cut signature data do not estimate this weighted line integral. |
| Preserve the value–selected-flux residual identity and distinguish exact lexicographic from tolerance-banded optimization | **Accept** | A small pointwise tolerance does not control raw slope jumps; numerical feasibility error remains separate. The residual identity is not evidence that a banded solver optimized the exact stage-1 face. |
| Correct squared-displacement epistasis with the additive-vector null | **Accept** | The thresholded additive-vector null is already in the v37 audit. Double-KO flux vectors remain absent, so `z`, its norm, and the vector-level excess cannot be evaluated from current files. |
| Make biology distinguish schedule, burden, sensitivity, and crease hypotheses | **Accept as a design principle; modify the current test** | P0 sensitivity and burden are nearly rank-identical on the available scored genes, leaving little leverage for a matched discordance test. P0 itself has no resolved selected-flux Jacobian change; regression on P0 cannot identify crease-specific transcription. |
| Make the support function of a declared projected optimal set the organizing object | **Accept for theory; do not confuse it with a computed full fan** | The integrated manuscript now states the support-function identification and exposed-face proposition. It distinguishes the exact biomass face, the exact growth-and-parsimony face, and a tolerance-banded implemented set. |
| Certify the full environmental/optimal-set fan | **Accept; first projected milestone now has a numerical/tolerance outer-vertex attainment pass for the solver-pinned affine primary face** | The 24-direction outer-polygon pair regions cover the environmental cells and their boundaries with residual-checked primal witnesses. This does not certify the exact-rational primary face or the full 2,583-coordinate fan; genome-scale complete enumeration has not been run. Details and limits are below. |
| Classify events as unavoidable/optional/undetected across tie-breaks | **Modify** | Such labels require a declared readout family, tolerance, and the same fixed readout across a crossing. Five seeds can witness possibility or refute unavoidability; they cannot certify the universal fan. |
| Add a strictly convex or Steiner-type canonical selector | **Modify** | These are optional reporting conventions, not selector-independent biology. The current positive-weight random tie-break is not the isotropic Steiner point; do not rename it or imply canonicality. |
| Use straight transverse probes to identify a selected-map crease | **Accept as a future discriminating design** | Requires oriented probes through the same local facet and adequate direction-matrix rank/conditioning. No such new probe series was run here. |
| Interpret four-corner interactions as mixed Hessian mass | **Accept with an explicit interior-surface model** | Four genotype endpoints alone do not identify the titration surface; GPR-imposed creases must be separated from LP rerouting. |
| Promote the current random-cut work to multi-model event-type prevalence | **Reject that inference; retain it as a location/signature pilot** | The existing iML1515 arm has a 34×34 signature grid, 350 counted boundary edges, and 4,000 sampled cuts yielding 25,107 signature-change labels. Those labels are not event-level value/selected-flux/FVA classifications. |
| Fit the full matched-versus-mismatched path-response matrix and reaction-association-set-weighted gene analysis | **Defer / modify** | Existing P0, M3D, GSE4706, and archived cross-omics tables permit scoped descriptive comparisons, but this turn only completed the P0 sensitivity/burden replay. The P0 sensitivity and burden ranks nearly coincide; condition-specific response coverage and independent reaction-level measurements are incomplete. No equal-weight reaction-association-set analysis was added. |
| Add Gal, Adler–Monteiro, Jansen–de Jong–Roos–Terlaky, Walkup–Wets, Robinson, and Schneider citations | **Defer pending source-by-source verification** | The integrated text currently adds/uses Borrelli, Hoffman, Danskin, and Rockafellar at the relevant claims. Key presence is checked, but a complete claim-to-source bibliography review is not done; further references should not be added from memory alone. |
| Add Steiner averaging, broad single-gene concavity, or unqualified “curvature” claims | **Reject the unrestricted versions** | Keep the concavity claim on reference-anchored knockdown axes; keep Gaussian/angle-defect statements signed and scoped; do not identify shadow-price changes or active-set signatures with selected-flux creases. |
| Split into two papers, remove whole theory sections, add p=3 and a diagnostic package | **Defer as editorial/research decisions** | The current evidence does not determine the best split. A diagnostic should wait until event definitions and certification outputs are frozen. The p=3 study needs a declared model/domain and was not run. |

### Explicit fan target and completeness criterion

For a future complete certificate, use the following unambiguous target unless the study is deliberately changed:

- **Model:** repository `data/bigg_models/iJO1366.json`.
- **Optimal set:** exact primary-biomass-optimal flux set before pFBA or the final tie-break,
  `P_bio(theta) = {v : S v = 0, ell(theta) <= v <= u(theta), c^T v = Phi(theta)}`.
  This is not the exact growth-and-parsimony face or the engine's tolerance-banded set.
- **Environmental domain:** uptake-capacity coordinates `q_glc in [1,5]` and `q_O2 in [5,22]`; every other model bound is fixed to the repository model. This is the rectangle used by the existing 5×5 exploratory grid. The separate L-shaped witness covers only its declared union of uptake rectangles, not this full rectangle.
- **Full readout space:** all 2,583 reaction-flux coordinates (`pi = I`), with fixed support directions `w in R^2583`. A tractable first milestone is the complete projected fan under `pi(v) = (v_PGI, v_G6PDH2r)` over the same domain; that is still not the full reaction-space fan.
- **Completeness:** enumerate/cover every environmental polyhedral cell and every projected normal-cone region, including boundaries, and certify support maxima/no omitted vertices or cells over the full declared domain. A finite direction sample, a parameter grid, or basis/signature changes alone does not meet this criterion. Exact-rational or rigorously outward-bounded primal/dual certificates are needed for a formal claim.

**Current boundary:** the earlier single-environment result at `(q_glc,q_O2)=(5,22)` found a numerical singleton at support tolerance `5e-7` (maximum coordinate-width bound `3.15e-8`), but did not address the environmental fan. The original 12-direction output, `IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json`, remains a deliberately incomplete baseline; it is superseded for numerical-fan progress by the follow-up artifacts below. The 5×5 grid remains exploratory.

### Follow-up: cellwise outer-vertex attainment for the solver-pinned face

Adaptive normal probes led to four added integer-ray hypotheses in round 1 and eight in round 2, for 24 fixed support directions total. The added rays were inferred from numerical edge normals; they are not exact-rational normal-ray proofs. Round 1 produced 131 exact-area cells, where 64 centroid probes found an edge normal over `1e-3` from the 16 then-current directions. Round 2 produced 187 exact-area cells; all 187 centroid hulls passed and none had an edge normal over `1e-3` from the 24 directions. The boundary diagnostic passed all 384 unique partition-vertex probes with no such normal flags. These centroid/vertex checks are finite diagnostics, not themselves interior-coverage proofs. The 187 closed candidate environmental cells exactly cover all 10 primary triangles by Fraction area checks; at each cell the 24 exact-Fraction dual upper planes define a bounded projected outer polygon.

The key follow-up artifact is `IJO1366_PGI_G6PDH2R_OUTER_VERTEX_ATTAINMENT_2026-12-07.json`, reproducibly generated by `certify_ijo1366_outer_vertex_attainment.py`; the standalone summary and scope statement are in `arena agent main workspace/audit_package/optimal_set_fan/PROJECTED_FAN_TOLERANCE_CERTIFICATE_2026-12-07.md`. For each cell it enumerates every nonempty pair of nonparallel outer halfplanes and the exact environmental region where their intersection is an outer-polygon vertex. It records **2,101 pair regions and 8,323 region-vertex witness checks**, using 4,645 unique support-LP cache entries. Every LP witness matched its affine outer vertex within `2.46e-8`; maximum reported equality/bound residual was `1.70e-10`; no witness check failed. Convex interpolation of the residual-checked witnesses across each exact pair region supplies the lower/attainment side, while the corrected dual planes supply the outer bounds. Thus, for the solver-pinned affine primary face and declared tolerances, the finite outer polygon is cellwise attained—not merely sampled at environmental points.

`verify_ijo1366_outer_vertex_region_enumeration.py` independently implements the exact-Fraction convex clipping/area routines and re-enumerates all **51,612** support-plane pairs. It finds 2,101 positive-area regions, zero nonempty line/point-only regions, and exact agreement with every serialized region; it also verifies the count and pass flag of all 8,323 linked vertex witnesses and the exact-area coverage. This replay does not rerun the LP witness solves. As a supplementary check, the 24-plane outer polygons were compared with pointwise hulls at **571** cell-centroid/partition-vertex probes; the maximum outer-vertex distance to the numerical hull was `2.12e-8`, with no sampled plane violations. The cellwise pair-region interpolation—not those finite probes—is the interior-coverage argument.

This is a **numerical/tolerance completion of the first `(PGI,G6PDH2r)` milestone for the solver-pinned affine face**, not an exact-rational certificate of the true primary-biomass-optimal set. The five-cell primary envelope has maximum reported gap `1.276e-7`, and its affine face pins come from floating-point primal objectives. Dual upper planes use exact Fraction arithmetic over the binary-float LP representation, but primal witnesses are only residual-checked; no rigorous Hoffman correction converts those residuals into exact feasible fluxes. The artifacts deliberately retain `exact_rational_primary_optimal_set_certified: false` and `full_reaction_space_fan_certified: false`. The exact-rational primary-face proof and the broader 2,583-coordinate fan remain open.

### Proof and citation review boundary

I checked the new support-set proposition directly: the support subdifferential is the maximizing face, and separation recovers the compact convex projection from all support inequalities. I added local citations to Danskin/Rockafellar for that identity, Borrelli et al. for the multiparametric-LP chamber statement, and Hoffman for the fixed-matrix right-hand-side error bound. The build-input manifest was refreshed and verified: 8 local build inputs resolved, all 30 citation keys matched 30 bibliography entries, with no missing or uncited keys; the structure checker found 79 unique labels and no unresolved internal references. The available audit-integration checks passed, including the support-proposition presence check.

The earlier adjudication checked three targeted proof repairs and the narrow math-audit script checked selected computations. This is **not** a review of every proof or every citation in the 4,224-line manuscript. Structural/reference-key checks do not validate whether every citation supports its associated sentence. No TeX engine (`pdflatex`, `latexmk`, `xelatex`, `lualatex`, or `tectonic`) is available for a fresh build. The full proof-by-proof and claim-to-source review remains open; no claim of full review is made.

## 3. Which biological predictions can be tested with existing data?

### New P0 sensitivity-versus-burden replay

The new replay uses the archived average Jacobian from eight locally certified stage-3 corner triangles, the existing 57-point P0 schedule, the frozen score/burden features, the existing M3D response table, and the completed GSE4706 per-gene outcomes. It does not refit or tune an outcome model.

| Comparison | Denominator and result | Interpretation |
|---|---|---|
| P0 score reconstruction | 433 fixed-roster genes; 424 nonzero scores. Max absolute replay error `5.89e-11`; the maximum absolute oxygen sensitivity is `1.65e-12`. | On this audited affine path the score is, to numerical tolerance, glucose sensitivity times the imposed uptake-schedule change. |
| Sensitivity versus burden ranking | Same 424 positive-score genes. Median absolute percentile-rank gap `0`, 90th percentile `0.00472`, maximum `0.0271`. | Nearly all ranks coincide. The largest gap is shared by `b3187` and `b4040` (about 2.7 percentile points; glucose sensitivity `2.22e-5`, maximum flux `1.08e-4`, score `3.11e-5`); the next tied group is about 2.36 points. These are small rank shifts, not a usable discordant comparison. The full per-gene table is in `P0_GLCO2_SENSITIVITY_PER_GENE_2026-12-07.csv`. |
| M3D response | 424 genes; Pearson `r=0.39535` for log glucose sensitivity, `0.39535` for log deposited score, and `0.39655` for log maximum flux burden. Corresponding Spearman `rho=0.4290`, `0.4296`, and `0.4300`. | Descriptive same-compendium associations; near-equal results do not distinguish schedule sensitivity from burden and do not establish a crease mechanism. |
| GSE4706, 40 h | 236 eligible genes: 135 with 3 arrays and 101 with 2; no imputation. Spearman with the existing log response outcome: sensitivity `0.0791`, score `0.0793`, burden `0.0800`. | Weak post-hoc rank association. The locked external-transfer screen failed: `Delta MSE=-0.01260`, 95% interval `[-0.02963,-0.00101]`. |
| GSE4706, 500 h | 422 eligible genes: 193 with 3 arrays and 229 with 2; no imputation. Spearman: sensitivity `-0.0497`, score `-0.0499`, burden `-0.0496`. | No positive rank signal. The locked screen also failed: `Delta MSE=-0.00119`, 95% interval `[-0.00436,0.00167]`. |

GSE4706 remains retrospective, post hoc, and exploratory—not confirmatory and not a matched P0 replication. The 433-gene roster is preserved; the two genes without mapped probes are not imputed; eligibility requires at least two of the three arrays. GSE4706 has no measured uptake trajectory for matching P0. The failed screen must not be reframed as successful prediction.

### Other available biological evidence and limits

- **PRECISE:** 15 exact-metadata-matched within-study deletion/control contrasts across 12 target genes, 2–3 samples per arm, matching 11 recorded environment fields. The derived output contains 1,380 module rows (15×92). These are descriptive iModulon activity shifts—not gene-level differential expression, independent validation, or score-specific predictions. The replay is documented in `V50_EXISTING_OMICS_REANALYSIS.md` and `companion_v50/biological_evidence_v50/`.
- **Archived cross-omics:** the checked derived-table associations are positive for M3D and GSE64021 transcript responses, but near zero for the Schmidt triplicate proteome and GSE64021 single-shot protein readout. This is not raw-data reprocessing or paired transcript-to-protein validation.
- **Keio growth labels:** existing work supports a retrospective model-relative phenotype association, not prospective deployment or causal rescue.
- **What is unavailable:** double-KO flux vectors needed for vector-level epistasis; matched time-resolved sham/continued-KO/restoration arms; independent reaction-level flux changes under P0; and matched transcript/protein response data tied to the exact nutrient trajectory.

Thus some retrospective transcript and knockout-response comparisons are testable, but the available data do not validate new crease-specific, protein-level, restoration-specific, or organism-level causal predictions.

## 4. Biological comparisons and prevalence: completed pilot and remaining study

### Finite-grid flux/value visibility pilot

I recomputed the archived 13 M1 sweep arrays at the shared absolute threshold `1e-6`, comparing flux secant-slope jumps with biomass-value secant-slope jumps at the same interior sample nodes. This is a sampled-output diagnostic, not an exact polyhedral event classification.

- **Denominator:** 1,934 interior sample nodes across 13 purposively selected paths (three 250-point environmental sweeps and ten 121-point knockdown sweeps).
- **Numerator:** 91 nodes with a thresholded aggregate flux-slope jump; 41 also have a growth-value kink at the same sampled node; 50 do not; zero value-only nodes. Eleven of 13 sweep families have at least one flux label and at least one value label.
- **Interpretation:** `41/91` is co-location at the sampled-node level; `50/91` is “flux-only relative to biomass at this same grid node.” It is not an FVA-only class, not an exact selector-only event rate, and not 91 certified distinct walls. A true event between grid points can yield phase-dependent or adjacent stencil labels.
- **Reproducibility:** `analyze_m1_sweep_value_visibility_pilot_2026-12-07.py` cross-checks its per-sweep counts against the archived E32 summary and writes `M1_SWEEP_VALUE_VISIBILITY_PILOT_2026-12-07.json`.

### Requested multi-model random-cut prevalence study: not yet completed

The existing iML1515 random-cut artifact has 4,000 cuts and 25,107 active-set-signature-change labels from a 34×34 signature grid. It estimates a distribution of sampled signature-change locations for that one model/grid. It does **not** provide per-event growth-slope changes, selected-flux Jacobian jumps under multiple fixed selectors, or coordinate/joint FVA ranges. The 13-sweep pilot above is also purposive and does not repair those gaps. No prevalence fraction for “value-visible / selector-only / FVA-visible” events across public models is reported here.

A valid follow-up should freeze: (i) model and environment domain; (ii) exact biomass-optimal versus growth-and-parsimony or tolerance-banded set; (iii) environmental cut law and cut-level denominator; (iv) fixed readout/selector family; (v) event resolution/noise threshold; and (vi) complete support/FVA queries needed to separate value, selected-flux, and optimal-set-range events. Cuts, not multiple events from one cut, should be the sampling unit for uncertainty. The four model files loaded in the earlier metadata scan are only available model inputs; no multi-model fan or FVA prevalence run was performed.

## 5. Stable integration boundary

The stable integration for this continuation includes the adaptive projected-fan audit scripts and outputs, the exact pair-region replay, the numerical/tolerance certificate summary, and this review update. The previously scoped v37 support-function/citation edits, sensitivity replay, finite-grid pilot, and PRECISE reanalysis sidecar remain part of the review package. Unrelated V50/V49 manuscript, release, and verification changes remain outside this integration. The genome refresh, exact-rational primary-face proof, full 2,583-coordinate normal fan, and broader proof-by-proof/citation review remain open; do not describe them as finished.
