# M3D response and annotation audit inputs

The response audit scripts are under `audit_v37_m3d_response_aggregation.py` and `audit_v37_m3d_annotation_dependence.py`. They use inputs already present in the repository at pinned source commit `c796b8907a00f36f4e951e5ce749a48ad583b92a`; the staged package does not duplicate the 30 MB expression matrix. Paths and SHA-256 values:

- `arena agent main workspace/revision_reproducibility/data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6_chips907probes4297.tab` — `abca6ad10106d4f0201b6d4b67b2e19c7472f898cf28010284ecc34aad71e142`
- `arena agent main workspace/revision_reproducibility/data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6.probe_set_descriptions` — `ae8f459529059b723fd9d158907c1c312c7bc9dc271ee782aaf9f0c806662e70`
- `data/precise/data/gene_info.csv` — `fe09e13f0ed918adf64588ce68653257bbd5d758eadf3483a7b9b2215965218d`
- `data/precise/data/TRN.csv` — `5442befe3771ea39ddc25b4f1f998a9eeaf5f40cbe1076e764465c975adedf3c`
- `data/precise/data/imodulon_gene_bnumbers.txt` — `5a0a18076e38d97cda1f3bbd07333c15c49b1ae39f6ee40ddefcd40be1ed773a`
- `download/deepseek_bridge/v6_layer_decision.csv` — `894fa4a2afe82295a146e9bd1021639741db5c9b2edd76e39d8d0da3a998ed70`
- `download/novelty_v20_e27_schmidt_replication.csv` — `cd065b12e7aad118026ce120391189cbebd3acbd9ea8a24f87642b1901a2908a`

Run from the repository checkout with `python audit_package/v37_release/audit_v37_m3d_response_aggregation.py` and `python audit_package/v37_release/audit_v37_m3d_annotation_dependence.py`. The response script locates the matrix in the archived workspace directory or the repository-root data tree, and writes its tables/reports beside itself. The annotation script consumes the generated per-gene table and the packaged TRN/iModulon membership files.

These analyses reconstruct the chosen response and perform exploratory alternatives/influence diagnostics. The mean/median/signed-terminal alternatives are post hoc; leave-one-group-out ranges are not cluster-adjusted confidence intervals. An overlap-aware uncertainty analysis remains open.
