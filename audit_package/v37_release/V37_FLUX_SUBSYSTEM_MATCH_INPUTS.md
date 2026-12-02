# Exploratory flux/subsystem-matched audit inputs

Scripts: `audit_v37_flux_subsystem_matching.py` and `audit_v37_flux_subsystem_matched_annotations.py`. Input hashes:

- `prediction_test/gse4706/model_source/iJO1366.json` — `2ae842782a7321a29389eb668eb397939a048c7d1e1aa27958375e8ecb61871f`
- `prediction_test/gse4706/model_features.csv` — `ca267dda03682b42d703e211cf08d966eaa464f4f162707b4dad839590b1de55`
- `prediction_test/gse4706/kappa_mu_locked_P0.csv` — `8c9e49798d21439acd56917366030aab3fc407f13af49f20c4083f012a020f55`
- `V37_M3D_RESPONSE_PER_GENE.csv` — hash is embedded in the match-audit JSON.
- `response_audit_inputs/TRN.csv` and `imodulon_gene_bnumbers.txt` — hashes are embedded in the matched-annotation audit JSON.

The locked P0 score source is documented in `prediction_test/gse4706/INPUT_AUDIT.md`; it was copied from public repository commit `9085e1c57ce50915765e42c989642e3331471c5c`. The per-gene P0 max-flux feature was independently rebuilt and is hashed in the audit JSON. Its 424 nonzero scores match the M3D response-audit scores to floating precision.

Matching assigns one modal subsystem by the number of GPR-associated reactions (alphabetical tie-break), then matches top-quartile score genes to lower-score genes within subsystem and broad P0 max-flux strata. Only 19/110 top-quartile genes match in the coarsest two-bin design; finer strata have less overlap. Matched effect summaries vary with binning and no p-values or confidence intervals are claimed. This is an exploratory common-support diagnostic, not a confirmatory adjusted enrichment test.
