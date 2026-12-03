# Pass 4 audit: Keio matched records and preprocessing

## Scope and provenance

Retrieved the listed artifacts directly from the historical Git repository at commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa`. Copies of the two E15 CSVs, two E12 CSVs, result summaries and relevant scripts are in `evidence/keio_pass4/`. SHA-256 hashes and independently computed tables and metrics are in `propagation_pass4_regression.txt`; reproducible script: `checks/keio_artifact_reconciliation.py`. The check uses archived computed rows. It does not rerun flux-balance optimization, independently rematch the original Baba spreadsheets, establish experimental truth, or independently validate all Keio arms.

## Resolved: the 217 → 180 discrepancy

The historical-medium E15 CSV and glucose-only E15 CSV each contain exactly 1,212 unique b-numbers and join one-to-one with identical Keio calls and model-essentiality flags. The cross-tabulation in **both** is:

| Keio call | Model nonessential | Model essential |
|---|---:|---:|
| E | 41 | 89 |
| N | 896 | 180 |
| u | 6 | 0 |

Thus the defined stratum Keio N / model essential is **180 in both matched files**; the manuscript's prior claim of a change from 217 to 180 contradicts these pinned rows. The origin of 217 is not established. This adjudicates the count without assuming a cause for the error. The E15 high-confidence model-gap count is 30 in both. Separately, the E12 computed CSVs match one-to-one on all 1,367 gene IDs and show 289 essential and zero changed labels. These checks do not establish anything about raw primary-source matching beyond what is recorded in the CSVs.

## Newly surfaced preprocessing dependency

The pinned direct E15 scripts use `log10(max(1, kV))`. In the binary matched set, none of the 1,206 historical-medium kV values is below 1, whereas 176 glucose-only values are. This is materially different from the manuscript's unqualified `log kappa`, and depends on the implied units and scaling.

Recomputations from the two CSVs reproduce historical and glucose-only Pearson correlations 0.084662 and 0.229693, AUCs 0.712600 and 0.737471, and held-out confusion counts (58,265,3,36) and (196,127,6,33), respectively, using the deposited floor and train/test seed. Replacing the floor by the ordinary log for the positive corrected-medium values gives Pearson 0.194380, AUC 0.738583, and confusion (149,174,5,34), using the same stratified split and balanced logistic-regression protocol. This is a **sensitivity analysis**, not a choice of superior preprocessing or a new validation. Scikit-learn numerical implementation/version, archive provenance, cohort and model assumptions remain relevant.

## Manuscript integration and open work

The incorrect historical change is replaced with the supported 180/180 result; the matched-row cross-tabulation, scope and direct-arm floor sensitivity are in a new manuscript remark. No claim is made that all other arms use the same transformation or that the whole benchmark pipeline was rerun. Further work: trace preprocessing in E12/E16 and multi-axis scripts, audit train/test selection and metric propagation, and determine whether the count 217 belongs to some different cohort. The full LaTeX → BibTeX → LaTeX ×2 build passed, 81 pages, without undefined references/citations, duplicate labels, overfull boxes or float-too-large warnings. Source SHA-256 `4bc4d9f911cfc675832ab635303296f5b55d83e2164c7946f9462e0f795d0ca9`. The manuscript remains not submission-ready.
