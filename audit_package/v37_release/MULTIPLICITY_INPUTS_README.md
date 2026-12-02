# Multiplicity-audit input snapshot

The selected inputs below were fetched from GitHub `main` at commit
`c796b8907a00f36f4e951e5ce749a48ad583b92a`, not from the local v37
build. Their SHA-256 hashes are in `MULTIPLICITY_INPUTS_SHA256.txt`.

- `multiplicity_inputs/m1_m3/m1_summary.json`: all run-level M1 MWU p-values and the 13-run S1 inventory.
- `multiplicity_inputs/v17_insight_substantiation.json`: four-cutoff branch-adjacency family, three-class mass-share family, M3 order diagnostics, and existing enrichment-family summaries. The pinned `multiplicity_inputs/v17_insight_substantiation.py`, plus `multiplicity_inputs/m1_m3/m3_path.csv` and `m3_pairs.csv`, support direct reproduction of the separate n=66 order-rule and n=160 footprint-overlap/order tests; hashes are listed in the manifest. See `V37_66_PAIR_COUNT_ADJUDICATION.txt` for the recovered denominator clarification.
- `multiplicity_inputs/deepseek_bridge/v5_e24_recalibration.json`: M3D primary-association diagnostics.
- `multiplicity_inputs/novelty_v15_reaction_sampling_e22.csv` and `multiplicity_inputs/deepseek_bridge/v6_layer_decision.csv`: exact E22/V6 gene-panel flow and zero-score IDs.
- `multiplicity_inputs/deepseek_bridge/v1_value_function.json` and `multiplicity_inputs/scripts/deepseek_bridge_report_content.py`: V1 event census and report-script denominator for its cut ratio.
- `multiplicity_inputs/deepseek_bridge/v6_layer_decision.json`: V6 57-point path-kink and strain totals.

The CRP activation/repression pair and P1/P2 path-specific partial-correlation p-values are adjusted from rounded values printed in the v36/v37 manuscript because a retained row-level p-value artifact was not identified in this pass. The two within-operon permutation p-values are only reported as `<2e-4`, so only an upper bound on adjusted q is available. These three cases are labeled accordingly in `V37_MULTIPLICITY_AUDIT.csv`.

This is a narrow multiplicity-evidence snapshot, not the full frozen v37 release package or a replacement for the unrun 372-check suite.

The v17 M3 path and pair tables plus their pinned script are now included. The n=66 order-rule statistic and n=160 footprint-overlap/order statistic are separate tests; the latter reproduces the reported rho/p. See `V37_66_PAIR_COUNT_ADJUDICATION.txt` and the package-relative hash manifest.
