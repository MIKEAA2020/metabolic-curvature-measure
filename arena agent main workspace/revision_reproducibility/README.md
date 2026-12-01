# Revision reanalysis inputs and rerun guide

This folder contains only the inputs needed to rerun the follow-up checks described in `../revision_execution_plan.md`. It is deliberately separate from the public repository clone and its excluded `.cache` path.

## Source freeze and provenance

- Public repository commit: `9085e1c57ce50915765e42c989642e3331471c5c`.
- Locked predictor: `download/deepseek_bridge/v6_layer_decision.csv` (`log10(kappa_mu)`).
- Existing per-gene outcomes: E25 platform/class (`download/novelty_v18_e25_platform_class.csv`), E27 Schmidt (`download/novelty_v20_e27_schmidt_replication.csv`), E26 PaxDb/GSE protein (`download/novelty_v19_e26_protein_abundance.csv`), E24 PRECISE (`download/novelty_v17_option_a_e24.csv`), and E22 gene/reaction panel (`download/novelty_v15_reaction_sampling_e22.csv`). These CSVs are inherited source artifacts; where noted, outcomes were independently reconstructed from processed source tables.
- M3D E. coli v4 Build 6 source archive: http://m3d.mssm.edu/norm/E_coli_v4_Build_6.tar.gz. Archive SHA-256: `e73088f7b9318dd592a9790683fa1255c0dfc38f7813ff2a744ee2dd73fa976e` (verified after download). The processed 4,297-probe × 907-array matrix is retained here; its SHA-256 is `abca6ad10106d4f0201b6d4b67b2e19c7472f898cf28010284ecc34aad71e142`.
- GSE64021 processed TPM tables: GEO series https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE64021; associated preprint DOI https://doi.org/10.1101/2023.03.23.533988; proteome accession PXD001640, DOI https://doi.org/10.6019/PXD001640. The sample files and gene-name mapping are copied under `data/gse64021/` and `data/precise/data/gene_info.csv`.
- Schmidt et al. 2016 supplementary protein table and mapping: DOI https://doi.org/10.1038/nbt.3418; PRIDE PXD000498, DOI https://doi.org/10.6019/PXD000498. Processed source tables are under `data/schmidt2016/`.
- Operon groups used for block sensitivity come from the checked-in PRECISE `gene_info.csv` (`operon` field); this is an imperfect dependence block and is not a regulon/pathway model.

## Persistent scripts in `/home/user`

```bash
python reanalyze_transfer_locked_kappamu.py
python validate_transfer_outcomes_from_processed_sources.py
python validate_m3d_outcomes_and_locked_transfer.py
python operon_dependence_sensitivity.py
python primary_covariate_incrementality.py
/home/user/.venv/bin/python reference_growth_deletion_control.py
/home/user/.venv/bin/python extended_empirical_controls.py
/home/user/.venv/bin/python flux_rank_nonlinearity_sensitivity.py
/home/user/.venv/bin/python audit_v6_peak_reaction_alignment.py
python revision_reproducibility/verify_bound_gradient_map.py
python revision_reproducibility/verify_alexandrov_bridge.py
/home/user/.venv/bin/python revision_reproducibility/scripts/e24_layer_decision_reproduce.py
/home/user/.venv/bin/python revision_reproducibility/scripts/e24_layer_decision_reproduce_4x.py
/home/user/.venv/bin/python revision_reproducibility/scripts/e24_layer_decision_reproduce_tight.py
/home/user/.venv/bin/python analyze_v6_path_corner_contribution.py
/home/user/.venv/bin/python compare_v6_refinements.py
/home/user/.venv/bin/python probe_v6_local_flux_maps.py
/home/user/.venv/bin/python certify_v6_lex_basis_stability.py
/home/user/.venv/bin/python calculate_v6_corner_map_path_split.py
/home/user/.venv/bin/python certify_v6_convex_patch_wide.py
/home/user/.venv/bin/python verify_saved_v6_convex_patch_certificate.py
/home/user/.venv/bin/python verify_v6_patch_edge_uniqueness.py
/home/user/.venv/bin/python derive_v6_convex_patch_wide_split.py
/home/user/.venv/bin/python certify_v6_reference_path_segments.py
/home/user/.venv/bin/python verify_v6_reference_path_segment_certificates.py
/home/user/.venv/bin/python v6_path_geometry_robustness.py
/home/user/.venv/bin/python summarize_v6_path_geometry_robustness.py
/home/user/.venv/bin/python decompose_v6_path_geometry_map_path.py
```

The dual-gradient-map check verifies the corrected lower/upper-bound sign convention by finite differences; the Alexandrov/normal-fan script reruns the repository verification battery. The battery confirms the 2-parameter upper-bound-only max-flow example: fan area 0.235000000 and dual-face image area 0.235000068. The V6 solver scripts regenerate the selected path and scores at 8x and 4x resolution; the path decomposition and comparison scripts summarize corner/interior mass and cross-resolution agreement. Earlier association scripts report row-wise estimates and gene-row bootstrap intervals, which are not dependence-aware; the operon sensitivity script additionally resamples operon blocks and computes equal-weight operon-mean correlations. The primary covariate model uses a manually computed operon-cluster sandwich covariance; it is a sensitivity analysis, not a held-out prediction test. `reference_growth_deletion_control.py` simulates all 435 panel single-gene deletions at reference glucose/O2 bounds (208 predicted essential under the stated threshold). `extended_empirical_controls.py` adds this predicted growth loss alongside model-derived flux level/movement and reaction-degree features; adding the single growth-loss variable to the broader controls leaves the locked-score coefficient positive (`0.181` SD, 95% cluster CI `[0.059,0.304]`). `flux_rank_nonlinearity_sensitivity.py` tests flexible rank controls. The deposited score's log rank correlates `0.99993` with max absolute-flux burden; the pointwise independent rerun gives `0.99998`. After 10-bin max-flux-rank controls, the deposited score's incremental in-sample `R2` is about `8e-7` with a cluster interval crossing zero. An additional argmax audit finds that curvature and absolute-flux maximizing reaction sets intersect for all 424 nonzero-score genes (first argmax IDs match for 423/424; `v6_peak_reaction_flux_alignment.json`). These same-model controls do not erase the primary association, but they caution against claiming incremental information beyond flux-level ranking.

## Same-endpoint path geometry stress test

`v6_path_geometry_robustness.py` evaluates a normalized-arclength resampling of the original polyline, a 12% rounded version, and the direct endpoint chord, each at 57 points. `summarize_v6_path_geometry_robustness.py` applies a conservative `1e-6` score-resolution floor (well above the measured solver-tolerance sensitivity; not a formal error bound). For 415 resolved genes, the polyline and rounded alternatives keep `r=0.415` and baseline-adjusted `r=0.278`, with gene-score ranks `rho>0.9999` against the locked path. But the total reaction second-difference mass falls from `288.77` to about `127.1` under normalized-arclength sampling, so absolute magnitude is parameterization-dependent. The endpoint chord is numerically affine at the sampled points (max flux deviation from endpoint interpolation `3.04e-12`); its largest gene score is `3.02e-10` and total mass `3.66e-8`, below the resolution floor. The raw positive residuals produce misleading correlations and are not interpreted. The chord has not received a primal-dual certificate, so this remains a sampled model sensitivity, not a certified or independent biological test. The solver-noise-aware result is `v6_path_geometry_robustness.json`; raw diagnostics are preserved separately as `v6_path_geometry_robustness_raw_unthresholded.json`, with path flux NPZs. A numerical common-Jacobian projection (`decompose_v6_path_geometry_map_path.py`) assigns the polyline/rounded sampled scores to the path component within `1.9e-10`/`1.4e-10` gene-score error; residual-map peaks are below `3.7e-10`. This is not a dual certificate for the alternatives and cannot rule out between-sample events.

## Independent solver reproduction and limits

The locked V6 solver result **has** now been independently regenerated with the repathed script under the pinned environment `numpy==2.3.5`, `scipy==1.17.1`, `cobra==0.30.0`, and `highspy==1.16.0` (`requirements-solver.txt`). The repathed SciPy engine explicitly pins primal/dual feasibility tolerances to `1e-7`, matching SciPy defaults; these are separate from the LP's `1e-9` lexicographic bands. The 8x rerun matches deposited per-gene `kappa_mu` and `kappa_v_lex` across the 433-gene panel within `9.1e-11`. Between 4x and 8x, the 424 positive `kappa_mu` scores have maximum absolute difference `3.98e-11` (log-score Pearson `1.0`, Spearman `0.99995`); positive `kappa_v_lex` scores have zero maximum absolute difference. The two refinements reproduce the same total second-difference mass to the displayed precision. An 8x tight-feasibility-tolerance rerun (`1e-9` vs `1e-7`) changes per-gene `kappa_mu` by at most `5.71e-11`, `kappa_v_lex` by `2.90e-12`, and saved fluxes by `2.37e-12`; the gene-score Pearson agreement is numerically 1. Results are in `v6_solver_tolerance_sensitivity.json` and `/home/user/e24_solver_reproduction_tight_tolerances.log`. Exact flux arrays are retained in the two `deepseek_bridge_rebuilt*` output folders; logs are `/home/user/e24_solver_reproduction.log` and `/home/user/e24_solver_reproduction_4x.log`.

The sampled 4x/8x trajectories are affine within each straight anchor interval to solver tolerance, and resolved second-difference mass is concentrated at four anchor centers. `v6_path_corner_decomposition.json` and `v6_refinement_comparison.json` record these checks. Important implementation correction: V6 defines each gene's `kappa_mu` as a **maximum over reactions and sampled second-difference centers**, not a sum over centers. The v25 mathematical definition now matches the implementation; the exact total-variation proposition applies to a separate sum-form diagnostic.

The selected-flux map/path split is now supported by **primal-dual convex certificates** rather than only ray sampling: the eight local 2D corner triangles are accompanied by endpoint certificates on every one of the seven straight segments of the complete fixed reference path. At each of the four nonzero corners, eight one-sided triangles (±20° ray endpoints at radius `0.05`) were checked across all three sequential LP stages. Convex interpolation of vertex primal/dual witnesses passes primal feasibility, stationarity, duality-gap, and cross-complementarity checks up to the logged HiGHS tolerances. Growth and pFBA values stay in affine branches (`mu` from `0.1030` to `0.3281`, `s2` from `91.69` to `247.11`). The stage-3 active-constraint matrix is full column rank on all patches after fixing variables with positive interpolated bound prices; barycenter solves agree with interpolated selected fluxes within `1.6e-12`.

The complete reference path also has endpoint primal-dual certificates on all seven straight anchor-to-anchor intervals; the independent checker verifies all three stages, reconstructs the sequential affine bands, and confirms all 57 stored flux points against the piecewise-affine path (`5.42e-12` max residual). Stage-3 active-rank checks pass on every interval (minimum Gram LU pivot `1.39e-5`); full details are in `v6_reference_path_segment_certificate_notes.md` and its generator/independent-check JSON files.

From the triangle-vertex Jacobians, `||K_glc||_1≈68.75450547`, `||K_O2||_1≤1.11e-10`, and `||K_+-K_-||_1≤3.30e-10`.  The symmetric split assigns reaction-level L1 mass `288.76892298` to path-tangent changes and `7.95e-9` to map changes. Under the actual peak/gene aggregation, path-only scores match all 433 locked scores within `4.57e-10`; map-only peaks are below `4.58e-10` per gene. Primary certificate/data files: `v6_convex_patch_certificate_wide.json`, `v6_convex_patch_vertex_primal_dual_data_wide.npz`, `v6_convex_patch_wide_map_path_split.json`, and its Jacobian/event/gene CSVs.

Scope: the triangle witnesses certify eight local 2D patches; the segment witnesses certify the full specified 1D reference path, including all 57 saved 8x trajectory samples (maximum affine residual `5.42e-12`). Together they support the event split along this one path, to floating-point tolerances. They do not certify a 2D neighborhood away from the eight triangles, the rest of parameter space, or other paths/environments. Earlier HiGHS basis fingerprints vary in stages 1–2; convex witness interpolation handles that local degeneracy. The custom shadow-price-jump statistic remains neither an MA mass nor a validated biological predictor.

All experimental inputs here remain processed matrices/tables, not raw sequencing reads or raw mass-spectrometry files. Solver regeneration therefore independently reproduces the model-based locked score, while the outcome reconstructions remain reconstructions from processed source data rather than raw-data rebuilds. The value-objective and flux-path diagnostics are mathematically distinct and should not be conflated.
