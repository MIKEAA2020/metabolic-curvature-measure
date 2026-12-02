# Second-stage evaluator inputs (withheld)

Do not provide these target-bearing inputs until the receiving evaluator confirms in writing that the analysis plan, predictors, joins, and folds are frozen.

1. **Target source:** GSE4706 series matrix, `GSE4706_series_matrix.txt.gz`, from `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE4nnn/GSE4706/matrix/GSE4706_series_matrix.txt.gz`; expected SHA-256 `20c63edfdfd1619f2412ddfc7c34acaedc8ea88d8140cb3fa13e92cdbe0b3720`.
2. **Already included, not an outcome:** `platform_GPL534_probe_gene_map.tsv`, a compact probe-to-ORF table extracted from GPL534; SHA-256 `12b61f62483f3136783fc9316cbc3fb9d12c19081dd1208141d97f25aa972c12`.
3. **Already included, metadata only:** `gse4706_sample_metadata.csv`, the six GSM identifiers, timepoints, replicate labels, channel roles, and source-condition descriptions. It contains no expression ratios; SHA-256 `4e362d2c204b98b1ef5249ea10c08427945caf20c88a0a91312a1fd7bf747257`.

The full GEO SOFT family file is not required for the frozen outcome construction and is not included. If the custodian uses a different matrix/platform release, record its checksum and stop for a protocol amendment rather than silently substituting it.
