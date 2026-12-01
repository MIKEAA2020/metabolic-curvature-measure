# GSE4706 external-transfer input audit (pre-outcome analysis)

## Purpose and status

Feasibility/provenance check only. No score–outcome correlation or predictive model has been fit. The GEO series matrix was parsed only for sample IDs, probe IDs, and dimensions; the GPL table was used only for probe-to-ORF coverage. The public series is not a blind prospective dataset: one GEO sample page viewed during source verification displayed the first few raw gene values. Do not describe any later test as blinded or preregistered before access to the data.

GSE4706 is a candidate external-transfer cohort, not a matched replication of the locked P0 environmental path. Its design is glucose-limited continuous culture (dilution rate 0.3 h^-1) sampled after 40 or 500 hours, compared to batch growth on glucose excess; it does not document the measured glucose/oxygen uptake trajectory required to claim a matched path test.

## Inputs and provenance

- Locked-score candidate: `kappa_mu_locked_P0.csv`, copied from public repository commit `9085e1c57ce50915765e42c989642e3331471c5c`, path `download/deepseek_bridge/v7_P0_glucose_decline.csv`.
  - SHA-256: `8c9e49798d21439acd56917366030aab3fc407f13af49f20c4083f012a020f55`
  - 433 gene rows, 424 nonzero `kappa_mu` values; counts agree with the v35 panel, but row-by-row identity to a v35-specific artifact is not independently established here.
- GEO series matrix: `GSE4706_series_matrix.txt.gz`, from `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE4nnn/GSE4706/matrix/GSE4706_series_matrix.txt.gz`.
  - SHA-256: `20c63edfdfd1619f2412ddfc7c34acaedc8ea88d8140cb3fa2e12e92cdbe0b3720`
  - 4,608 probe rows; six sample columns: GSM106337–GSM106342.
- GEO family SOFT: `GSE4706_family.soft.gz`, from `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE4nnn/GSE4706/soft/GSE4706_family.soft.gz`.
  - SHA-256: `ebd2cb9805775dd7f20b88eb99d6f7dba4eb41cbc7fca1252625700c560ed707`
  - Data-table fields include the log10(Cy5/Cy3) value and channel signal/background intensities.
- Platform annotation: `GPL534_family.soft.gz`, from `https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL534/soft/GPL534_family.soft.gz`.
  - SHA-256: `9aa247fba23586b7ba2d9de4c6840a9146d737305c585315264dcce5ae556ef7`
  - 4,608 probes; 4,286 have an ORF annotation, representing 4,237 unique ORFs.

## Coverage check

- Six arrays: three at 40 hours and three at 500 hours.
- 431 of the 433 locked-panel genes have at least one GPL534 probe; the two without a probe mapping are `b4407` and `b4467`.
- Six panel genes have two annotated probes; a gene-level aggregation rule must be fixed before any outcome analysis.
- The GSE sample records report values as log10(Cy5/Cy3), with Cy3 as batch-growth control and Cy5 as glucose-limited culture. GEO notes the ratios were not normalized across study arrays.
- Public M3D experiment metadata did not reveal an obvious Franchini/GSE4706 or glucose-limited continuous-culture sample set, but this is not conclusive proof of non-overlap. Verify sample/probe provenance before claiming fully independent validation.

## Candidate endpoint hierarchy (not yet executed)

If retained after provenance review, use the 40-hour response as the primary external-transfer endpoint; keep 500-hour response separate as secondary long-term adaptation (potentially involving evolutionary change). Define the gene-level response from the signed replicate log ratios first, then take absolute value for the magnitude outcome. Lock probe aggregation, feature definitions, grouped evaluation, and the decision rule before analyzing outcome values.
