# Workspace recovery inventory

## Recovery source and outcome

I compared `/home/user` against the baseline archive `/tmp/arena-workspace/hydrate.zip` (dated 2026-12-01). Before recovery, 119 baseline paths were absent, totaling 48,891,192 bytes (48.89 MB). They have now been restored from that archive without overwriting any existing file:

- `audit_package/prediction_test/gse4706/GPL534_family.soft.gz` — 28,653,779 bytes.
- 118 other baseline files — 20,237,413 bytes, chiefly older manuscript snapshots, build PDFs, LaTeX logs/auxiliary files, and small manifests.

The exact paths, sizes, SHA-256 values, and recovery source are listed in `WORKSPACE_RECOVERY_INVENTORY.csv` (119 rows plus header). Six of the absent baseline paths had exact content copies elsewhere in the workspace; those missing path copies were also restored. The old build PDFs/logs are reproducible from the corresponding TeX inputs, but they are now recovered rather than silently discarded. A full hash comparison of all 436 archive paths after recovery found 430 exact baseline matches and six current files with differing hashes/sizes. Those six current versions were retained without overwrite; baseline/current sizes and hashes are recorded in `WORKSPACE_BASELINE_DIFFERENCES.csv`.

A separate apparent deletion was found in `data/m3d/E_coli_v4_Build_6/E_coli_v4_Build_6.probe_set_descriptions` in the checkout. It was restored from the clone's `HEAD`. Three exact copies also exist under `revision_reproducibility/data/m3d/` and the two GSE4706 model-source folders; it was not irrecoverably lost.

## Space inventory

At inspection, `/home/user` occupied about 643 MB; `/home/user/audit1_gitcheck` alone occupied about 550 MB and is a reclonable partial Git checkout, including a 146 MB Git pack and repository data/scripts. The checkout contains local changes and generated outputs that must be preserved before removing it. I also created an `extracted/` scratch subtree inside it (about 5.1 MB) by reading tracked artifacts for the audit; these files are recoverable from the Git snapshot and are not unique results. `/tmp` occupied about 124 MB, dominated by the 119 MB hydration archive; that archive was used for recovery and has not been deleted.

## Preservation/push status

The Git checkout's pending analysis work was inventoried, copied into `audit_package/audit1_working/`, and committed locally as `da96644` (`Preserve Audit 1 and workspace recovery evidence`). The evidence payload contains the definition-correct V8 outputs, the superseded sum-over-stencils outputs explicitly labeled as superseded, two diagnostics, the V17 branch-stat reconstruction script/log and its needed inputs, the adjudication note, and this recovery inventory. The checkout's deleted tracked probe-description file was restored from `HEAD`; its modified original V8 script/output files were captured as superseded evidence before restoring the baseline tracked versions. A GitHub push was attempted to a new branch but failed because no GitHub write authentication is available in this environment. No remote push or Dropbox upload has succeeded. Therefore do not delete the inspection checkout, `/tmp/arena-workspace/hydrate.zip`, or any remaining untracked artifacts until a verified remote preservation succeeds.
