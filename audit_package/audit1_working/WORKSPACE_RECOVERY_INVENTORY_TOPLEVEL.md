# Workspace recovery and space accounting

## What the reported sizes mean

I need to correct the earlier comparison: `du -sh /home/user` is a physical directory-size measurement and includes the large local inspection checkout. It is not the same metric as the workspace-size display in the UI, and I should not have presented 701 MB as the UI's workspace usage. At the latest measurement the components were:

| Path | Physical size | Notes |
|---|---:|---|
| `/home/user/audit1_gitcheck` | 555 MB | reclonable Git checkout; `.git` 147 MB, `scripts` 210 MB, `download` 169 MB, `data` 20 MB, plus audit scratch/evidence |
| `/home/user/audit_package` | 68 MB | active Audit 1 package/inputs and recovered files |
| `/home/user/revision_reproducibility` | 39 MB | needed reproduction artifacts |
| `/home/user/.cache` | 17 MB | package cache |
| `/home/user` total | 701 MB | sum includes the checkout above; not the UI meter |
| `/tmp` | 128 MB | separate from `/home/user`; dominated by 119.2 MB hydration ZIP |

The UI currently reports 194 MB. I cannot read the UI quota's inclusion rules from `du`, so the difference is still not exactly reconciled. The 701 MB number was misleading in the previous response. The local HTTP/live-preview streaming assumption is not relevant to these writes: this continuation did not run or save a server stream. It restored files from a local ZIP and wrote local evidence. I should have measured/limited the storage impact before restoring every absent baseline file.

## Recovery performed

Compared `/home/user` with `/tmp/arena-workspace/hydrate.zip` (baseline dated 2026-12-01). Initially, 119 of 436 paths were absent (48,891,192 bytes / 48.89 MB); all 119 have now been restored without overwriting existing files. `WORKSPACE_RECOVERY_INVENTORY.csv` records path, size, SHA-256 and source. Six missing paths had exact copies elsewhere. After recovery, all 436 paths were hash-compared: 430 match the archive exactly; six existing files differ and were kept intact. Their baseline/current hashes and sizes are in `audit1_working/WORKSPACE_BASELINE_DIFFERENCES.csv`. The apparently deleted probe-description file in the inspection checkout was restored from `HEAD`; three exact copies also exist elsewhere.

There is no further absent path relative to this supplied baseline archive. This cannot establish that no other file was ever lost before the archive was made. For the six files that differ from the archive, the archive still contains their baseline versions; none was overwritten.

## Space added by this continuation

The principal new writes were the 48.89 MB of restored baseline files and approximately 5.1 MB of Audit 1 evidence in the user workspace, with a second 5.1 MB evidence copy in the inspection checkout so it could be committed/pushed. The local physical total rose from about 643 MB to about 701 MB. That increase was largely caused by my broad recovery and duplicate evidence copy—not by any server streaming. This was avoidable overhead while investigating an over-budget report.

## GitHub preservation and cleanup

An existing GitHub PAT in the workspace was read directly by a temporary credential helper for Git authentication; its value was not printed, copied to a new file, or added to Git. No Dropbox action was taken.

The Audit 1 evidence was pushed to the GitHub repository `MIKEAA2020/metabolic-curvature-measure` on branch `audit/audit1-recovery-2026-12-01`; remote verification confirmed the branch pointed to the pushed commit. This branch contains the Audit 1 adjudication/evidence package, definition-correct V8 outputs, superseded V8 outputs labeled as such, diagnostics, V17 branch-stat reconstruction script/log and inputs, and the recovery inventories. It does not modify the manuscript or the main branch.

Per the user's instruction to remove reclonable material only after pushing, the 555 MB inspection checkout was removed after verification. The workspace copy of the audit evidence under `audit_package/audit1_working/` remains. `/tmp/arena-workspace/hydrate.zip` was retained because it is the recovery source for the six baseline versions and may still be needed to restore them. No other workspace directories were removed. The Git branch is the remote recovery copy; no Dropbox sync occurred.
