# Revision execution plan — dependency order and current status

Updated: 2026-12-01. v22, v23, and v24 are preserved. Current working manuscript is `audit_package/journal_manuscript_v25_empirical_reconciliation_draft.tex`.

## Dependency graph

```text
0. Freeze source/versions + preserve baseline
          |
1. Join locked V6 kappa^mu to existing E25/E27/E26 outcomes
          |
2. Independently reconstruct outcomes from processed source tables
          |
3. Dependence and feasible covariate sensitivities
          |                         \
4. Reconcile claims in a new manuscript draft   5. Remaining confounder/network analyses
          |                         /
6. Regenerate locked V6 solver path at 4x and 8x (DONE)
          |
7. Decompose path corners vs active-set changes; finalize empirical scope
          |
8. Complete theorem-to-code verification, global selector/continuity scope
          |
9. Full clean rebuild, LaTeX compile, numerical ledger and submission package
```

The ordered work now separates computational reconstruction, the interpretation it enables, and the proofs/controls it cannot replace. Exact path reconstruction precedes event-decomposition claims; proof audit and additional empirical controls remain independent workstreams; the clean build waits for all substantive decisions.

**Next action:** continue step 8's theorem-to-code and global selector/continuity audit, while advancing the feasible empirical confounders in step 5. The convex-patch method and bounded-variable dual convention are documented and independently rechecked from saved primal/dual witnesses. The local selector is certified numerically on eight one-sided triangles around the four reference-path corners; the certificate bypasses changing stage-1/2 bases by convexly interpolating primal/dual witnesses. Do not generalize it to the rest of the path, all nearby directions, or other environments without new patches/certificates. The locked predictor definition is corrected to the implementation's max-over-stencils statistic.

## Status by step

### 0. Freeze sources and preserve baseline — DONE

- Repository commit fixed at `9085e1c57ce50915765e42c989642e3331471c5c`.
- v22/v23/v24 unchanged; v25 is a separate fork. Current SHA-256 freeze: v22 `c3bb647c11a6a733d808266a718e2ce02a81d435da2000f1e42e94991d39c87f`; v23 `29526f0e0e03380eaf63e28fd106a8f0ba29ed08bedfa15971cfa29b4b748763`; v24 `3400037e59a9f942fd787489a6134078ed698d83230bb5a6150d1d8e9eba45d7`.
- Inputs used for the current analyses are copied under `revision_reproducibility/` so reruns do not depend on the excluded `.cache` clone.

### 1. Locked-score transfer/protein joins — DONE

- Reanalysed outcome tables from E25, E27 and E26 with V6 `log10(kappa_mu)`; compared historical E22 `log10(kappa_V)` on the overlapping panel.
- Persisted scripts/results: `reanalyze_transfer_locked_kappamu.py`, `e25_e27_locked_kappamu_reanalysis.json`, and gene-level joined tables `e25_transfer_reanalysis_gene_table.csv`, `e27_transfer_reanalysis_gene_table.csv`.
- Main outcomes: M3D switch MAX `r=+0.206`, n=424; GSE64021 carbon-starvation MAX `r=+0.231`, n=239; GSE heat-shock MAX `r=+0.362`, n=239; PRECISE max arm `r=-0.044`, n=424; Schmidt S8 protein exhaustion `r=-0.093`, n=358; PaxDb baseline abundance `r=+0.339`, n=419.

### 2. Outcome-source validation — DONE for the outcomes used in v25

- Rebuilt GSE64021 carbon-starvation response from the checked-in TPM tables and reconstructed Schmidt S8 protein exhaustion response from S8/S6. Differences from deposited per-gene outcomes are at floating-point round-off (`max abs diff 1.78e-15`).
- Downloaded the M3D v4 Build 6 archive and verified SHA-256 `e73088f7b9318dd592a9790683fa1255c0dfc38f7813ff2a744ee2dd73fa976e`; independently rebuilt M3D switch/stress/stationary outcomes. Switch/stress table matches to ≤`4.45e-16`.
- Persistent scripts/results: `validate_transfer_outcomes_from_processed_sources.py`, `processed_outcome_validation.json`, `validate_m3d_outcomes_and_locked_transfer.py`, `m3d_outcome_validation.json`.
- Scope limitation: these are processed RNA/protein outcomes, not a raw-read or raw-MS rebuild.

### 3. Dependence and feasible covariates — PARTLY DONE; first sensitivities complete

- Operon-cluster bootstrap and equal-weight operon-mean sensitivities are in `operon_dependence_sensitivity.json`.
- Primary M3D exhaustion: gene r `+0.395`, operon-block CI `[+0.281,+0.503]`; equal-operon r `+0.344`, CI `[+0.250,+0.435]`.
- GSE carbon-starvation MAX: gene r `+0.231`, operon-block CI `[+0.006,+0.431]`; equal-operon r `+0.141`, CI `[-0.044,+0.327]`. This is materially less decisive than row-independent p-values suggest.
- PRECISE MAX: gene r `-0.044`, operon-block CI `[-0.205,+0.138]`.
- Schmidt S8 protein: gene r `-0.093`, operon-block CI `[-0.217,+0.040]`.
- Feasible OLS sensitivity with baseline expression, active/total reaction counts, and GPR class is in `primary_covariate_incrementality.json`. Score remains associated with M3D response under operon-cluster SEs, but the controls do not include growth response, active-flux burden, network centrality, or regulon membership.
- The locked score and historical E22 log-score are strongly correlated (Spearman `0.932`, Pearson `0.987` on the common positive-score set; two-predictor VIF about `38`). In-sample R²: controls `0.518`; add `kappa_mu` `0.544`; add old `kappa_V` `0.541`; both `0.545`. Thus there is a robust association beyond these simple controls, but only a small additional in-sample increment beyond the old score and no held-out prediction test.

### 4. Evidence and definite proof corrections in separate draft — DONE for this pass; further work remains

- v25 corrects the parametric-LP dual-face gradient map, withdraws the invalid extension of the scalar one-signed TV argument to vector `kappa_mu`, and rewrites the platform/protein narrative to match locked-score results.
- The direct V6 implementation audit found that `kappa_mu` is a maximum over stencil centers, not a sum; v25's formal definition now matches the code. The proposition retains the exact sum-form total-variation identity as a distinct diagnostic, and distinguishes it from the peak score.
- v25 preserves the strong primary transcript association and the theory’s conditional ambitions; it does not present fixed-seed uniqueness or global boundary matching as certified.
- No claim of platform-invariant prediction, protein-layer equivalence to zero, or demonstrated translation buffering is made.

### 5. Confounder/network and path-geometry analyses — PARTLY DONE; independent validation remains open

- Added trajectory-derived mean/max absolute flux, path total variation, adjacent-step flux change, reaction-network degree, and a reference-condition single-gene FBA growth-loss covariate to the same 424-gene M3D panel. The deletion simulation covers all 435 panel genes (208 predicted essential at the stated threshold). With the existing baseline-expression, active/total reaction-count, and GPR controls, in-sample `R2` rises `0.518 -> 0.556`; adding locked `log10(kappa_mu)` gives `0.570` (operon-cluster per-SD coefficient `0.185`, 95% CI `[0.064,0.306]`). Adding growth-loss alone to the same controls gives `R2=0.559`; the score coefficient remains `0.181` (95% CI `[0.059,0.304]`). Artifacts: `extended_empirical_controls.py`, `extended_empirical_controls.json`, `reference_growth_deletion_control.py` / `reference_growth_deletion_control.csv`, and the gene table.
- Steelman/limitation: The deposited-score/max-flux rank correlation is `0.99993`; the independently recomputed pointwise score/max-flux correlation is `0.99998`. Their reaction argmax sets intersect in all 424 genes, with first-argmax identities matching in 423; among 261 single-reaction genes, Spearman remains `0.99993`. Conditioning more flexibly on max-flux rank (5/10 bins) makes the added `kappa_mu` coefficient imprecise; with 10 bins `R2` changes `0.564637 -> 0.564638`, coefficient CI `[-0.288,+0.280]`, nominal cluster `p=0.98`. This is an in-sample control built from the same model/path, not independent biological measurement; it neither erases the primary association nor supports incremental information beyond flux level. Files: `flux_rank_nonlinearity_sensitivity.json`, `flux_burden_bins_sensitivity.json`, and `audit_v6_peak_reaction_alignment.py` / `v6_peak_reaction_flux_alignment.json` plus its gene table.
- Same-endpoint path geometry stress tests are now run at 57 equally spaced points in normalized uptake-space arclength: original polyline reparameterization, 12% rounded corners, and a direct endpoint chord. The original arclength and rounded paths preserve 415 resolved gene scores and the same response association (`r=0.415`, partial `r=0.278`); ranks match the locked score at `rho>0.9999`, though score mass falls from `288.77` to `127.1` under the alternate parameterization. The endpoint chord has max score only `3.02e-10`, total mass `3.66e-8`, and sampled fluxes are affine to `3.04e-12`; all gene scores fall below the conservative `1e-6` resolution threshold, so no correlation is reported from residuals. The chord is sampled but not primal-dual-certified. A numerical projection onto the common K from the certified corner triangles assigns the arclength and rounded sampled scores to the path component (max gene-score reconstruction errors `1.82e-10` and `1.40e-10`; residual-map gene peaks `3.37e-10` and `3.70e-10`). On the chord, path component is effectively zero (`3.98e-13` max gene score) and the residual is at the `3.02e-10` solver-noise scale. All alternate samples lie within `2.2e-11` of the common affine plane, but the paths are not covered by primal-dual certificates, so this cannot rule out between-sample map events. Results: `v6_path_geometry_robustness.json`, `v6_path_geometry_map_path_decomposition.json`, raw unthresholded audit explicitly labeled, and per-path NPZs; scripts `v6_path_geometry_robustness.py`, `summarize_v6_path_geometry_robustness.py`, and `decompose_v6_path_geometry_map_path.py`. This strengthens path-dependence caveats but is not independent validation.
- Remaining priorities:
1. Add independently measured growth-response and regulon annotations where exact ID mapping is possible.
2. Consider a pathway-aware dependence control only if annotation mapping does not induce post hoc selection; report as exploratory.
3. Use a held-out condition or genuinely independent, matched transcript/protein cohort only where design supports it; otherwise retain as a limitation.

### 6. Locked solver rerun, peak-score audit, and reference-path map/path split — full 1D path certificate DONE to solver tolerance; global parameter-domain scope OPEN

- Independently reran the repathed V6 solver against iJO1366 under pinned `numpy==2.3.5`, `scipy==1.17.1`, `cobra==0.30.0`, and `highspy==1.16.0` in `revision_reproducibility/requirements-solver.txt`; the repathed engine now explicitly sets the SciPy-default `1e-7` primal/dual feasibility tolerances, separate from the `1e-9` lex bands.
- Tight-tolerance sensitivity: a full 8x rerun at explicit `1e-9` primal/dual feasibility gives max per-gene `kappa_mu` difference `5.71e-11`, max `kappa_v_lex` difference `2.90e-12`, max flux difference `2.37e-12`, and growth-rate difference `5.0e-16` versus `1e-7`; score Pearson is `>0.999999999999999`. This directly tests whether solver feasibility tolerances overwhelm the lex bands on the locked path. Artifacts: `e24_solver_reproduction_tight_tolerances.log`, `v6_solver_tolerance_sensitivity.json`, and `revision_reproducibility/scripts/*_tight.py`. The seeded 8x reproduction agrees with deposited per-gene `kappa_mu` and `kappa_v_lex` for all 433 genes within `9.1e-11`; per-reaction fluxes and the selected path are saved in `revision_reproducibility/download/deepseek_bridge_rebuilt/v6_locked_path_fluxes.npz`.
- Also reran at 4x using `revision_reproducibility/scripts/e24_layer_decision_reproduce_4x.py`; the 4x/8x total L1 second-difference masses agree to the shown precision (`288.76892299` and `288.76892301`). In each sampled path, all resolved mass is at anchor centers: four nonzero centers above `1e-7`, with interior residual fractions `2.9e-11` (4x) and `1.0e-10` (8x). Each straight anchor interval is affine in saved sampled fluxes to max residual `3.3e-12` (4x) and `4.9e-12` (8x). Anchor-only recalculation reproduces every panel-gene score at machine precision relative to the regenerated table. See `analyze_v6_path_corner_contribution.py`, `v6_path_corner_decomposition.json`, per-resolution CSVs, and `compare_v6_refinements.py` / `v6_refinement_comparison.json`.
- **Implementation-level correction:** the locked V6 code computes `kappa_mu(g) = max_{r in R(g), j} |D2[j,r]|`, not a sum over stencils. The v25 definition was corrected to this peak statistic. The exact total-variation identity in Proposition `pathdecomp` remains valid for the separate sum-form diagnostic; it must not be described as the empirical E24 score. At the 4x/8x reference path, events are grid-aligned, so the peak over stencils equals the peak over the four resolved event jumps.
- **Local map/path split and convex-patch certificates:** at each of four nonzero corners, define incoming/outgoing triangles from the anchor and two rays rotated ±20° at radius 0.05 in `(q_glc,q_O2)`. The convex primal/dual witnesses certify all three sequential LP stages over each triangle, up to HiGHS tolerances; branch values stay `mu∈[0.1030,0.3281] < 1` and `s2∈[91.69,247.11] > 1`, so the lex tolerance/pin formulas are affine on the patches. Max residuals: primal rows `7.7e-13`, stationarity `7.6e-11`, duality gap `1.6e-9`, cross-complementarity `9.3e-10`. Stage-3 uniqueness is supported by full column rank of the active-constraint matrix on all eight patch interiors (minimum sparse-Gram LU pivot `1.39e-5`) and a separate check on all 24 triangle edges (minimum pivot `1.33e-5`); direct barycenter solves match interpolated fluxes within `1.6e-12`.
- **Full reference-path certificate added:** all seven straight intervals between the eight physiological anchors pass endpoint primal-dual interpolation for all three stages; an independent post-hoc checker reconstructs each LP bound and witness. Across the full path, `mu∈[0.0864786,0.4846534]` and `s2∈[80.2317,355.2498]`, so tolerance branches remain fixed. Stage-3 uniqueness rank passes on all seven segments (minimum Gram LU pivot `1.3908e-5`). Independent maximum residuals are primal rows `2.94e-13`, stationarity `2.82e-12`, dual gap `9.34e-10`, cross-complementarity `6.04e-10`; all 57 saved 8x flux samples match the certified piecewise-affine path within `5.42e-12`. Reports and witnesses: `v6_reference_path_segment_certificates.json`, `v6_reference_path_segment_independent_check.json`, `v6_reference_path_segment_witnesses.npz`, and console logs `v6_reference_path_segment_certification.log` / `v6_reference_path_independent_verification.log`, plus generator/checker scripts and notes.
- The triangle-vertex Jacobians give `||K_glc||_1≈68.75450547`, `||K_O2||_1≤1.11e-10`, and `||K_+-K_-||_1≤3.30e-10`. The symmetric split yields path-tangent mass `288.76892298` and map mass `7.95e-9`; the max reaction-event reconstruction error is `4.43e-10`. With actual peak/gene aggregation, path-only scores match all 433 locked gene scores within `4.57e-10`; map-only peak is below `4.58e-10` per gene. Combining segment and corner-triangle certificates supports the split along the **entire specified one-dimensional reference path**. Only the eight corner neighborhoods have 2D certificates; this is not a global parameter-space theorem.
- Certificate artifacts: `certify_v6_convex_patch_wide.py`, `v6_convex_patch_certificate_wide.json`, `v6_convex_patch_vertex_primal_dual_data_wide.npz`, independently reconstructed check `verify_saved_v6_convex_patch_certificate.py` / `v6_convex_patch_certificate_independent_check.json`, `derive_v6_convex_patch_wide_split.py`, `v6_convex_patch_wide_map_path_split.json`, `v6_convex_patch_wide_jacobians.csv`, `v6_convex_patch_wide_event_split.csv`, and `v6_convex_patch_wide_gene_peak_split.csv`. The edge-rank audit is `verify_v6_patch_edge_uniqueness.py` / `v6_patch_edge_uniqueness_check.json`. The smaller ±10°/0.01 patches are retained as an earlier, independent scale check. The basis-signature changes in stages 1/2 remain documented; convex interpolation, not a fixed basis, is the certificate strategy on the path segments and corner patches.
- This supports the scoped conclusion that the resolved reference-path peak score is carried by designed path-tangent changes at the four corners, not by detected local selected-map Jacobian jumps. It does not certify the rest of the reference path, other paths, or other environments. Alternative path parameterizations and their outcomes remain undone; the custom shadow-price-jump proxy is not a substitute.

### 8. Remaining proof and implementation audit — PARTLY DONE

- The corrected dual-gradient map has a local numerical check with both parameterized lower and upper bounds; the finite-difference gradient agrees within `6.6e-12`. The existing two-parameter max-flow test was rerun and gives fan area `0.235000000` versus projected dual-face area `0.235000068` for its upper-bound-only case. Scripts/results: `revision_reproducibility/verify_bound_gradient_map.py`, `revision_reproducibility/download/alexandrov_bridge/bound_gradient_map_check.json`, and the `ax_results.json` AX2b result.
- This verifies the local sign convention and the upper-bound toy identity, not every generalized lower/upper-bound Monge–Ampère face image. A full dual-face test with parameterized lower bounds remains a worthwhile proof audit.
- The code-to-theorem tolerance mapping is now explicit: `mu - delta_mu*max(1,|mu|)`, `s2 + delta_s*max(1,|s2|)`, outer max with original bounds, split caps, and SciPy/HiGHS `1e-7` primal/dual feasibility tolerances versus `1e-9` lex bands. The 1e-9 solver-tolerance sensitivity rerun shows negligible change on the locked path. Remaining: global fixed-seed final-face uniqueness and boundary matching outside the certified set. Stage-3 uniqueness is certified on the full fixed 1D reference path and on eight V6 corner triangles, but not throughout the remaining parameter domain. Keep the conditional theorem; do not extrapolate these certificates globally.
- Formula-level ledger: `/home/user/lex_selector_code_math_audit.md`; solver-tolerance sensitivity table: `/home/user/v6_solver_tolerance_sensitivity.json`. Recheck the polyhedral refinement and Monge–Ampère statements for assumptions/notation after the manuscript edits.

### 9. Clean build and verification — BUILD DONE; release audit NOT DONE

- Installed TeX Live `texlive-latex-extra` plus `cm-super-minimal` in the working environment and ran a clean three-pass `pdflatex` build to `audit_package/v25_build/journal_manuscript_v25_empirical_reconciliation_draft.pdf` (38 pages). Default microtype font expansion failed on the installed Computer Modern font setup; the successful build preloads `\\PassOptionsToPackage{expansion=false}{microtype}`. The manuscript source itself was not changed for the workaround.
- Pass 3 has no undefined-reference or citation warnings. Remaining layout warnings: five overfull hboxes, all below `9pt` (the largest 8.72pt); the prior 95pt overfull repository URL was corrected to a breakable `\\url`.
- Structural source checks pass: balanced braces/environments; no duplicate labels, undefined references, or missing citations. All 6 included figure files exist. No figures/tables were regenerated because the path sensitivity additions changed prose/statistics only and no existing figure encodes those new results. The number ledger, final checksums, public code deposit, and complete submission package remain undone; v25 is not yet a submission candidate. v22 remains immutable.

