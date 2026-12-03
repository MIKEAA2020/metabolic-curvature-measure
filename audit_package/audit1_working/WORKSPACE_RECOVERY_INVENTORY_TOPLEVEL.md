# Workspace recovery and space accounting

## Correction to the previous size report

My earlier **701 MB** statement was a raw `du -sh /home/user` measurement that included a separate 555 MB inspection checkout. It was not the UI workspace meter, and I should not have compared the two. That checkout has since been deleted after its evidence was pushed and verified. Current physical size is about **146 MB for `/home/user`**; `/tmp` is about **124 MB**, dominated by the 119.2 MB hydration archive. The UI had shown **194 MB** when the user reported it; I cannot query the UI meter's accounting rules or see whether it has refreshed after cleanup. The raw filesystem and UI measures are not directly interchangeable.

The intentional writes that raised the physical workspace during this continuation were chiefly restoring 48.89 MB of absent baseline paths and making duplicate evidence copies. This was avoidable overhead while investigating an over-budget report. The local HTTP/live-preview streaming assumption was not involved: no server stream was run or saved; files were restored from a local ZIP and evidence was written locally.

## Recovery and remaining absent files

Compared `/home/user` with `/tmp/arena-workspace/hydrate.zip`, dated 2026-12-01. Initially 119 of 436 baseline paths were absent (48,891,192 bytes / 48.89 MB); all were restored without overwriting existing files. `audit1_working/WORKSPACE_RECOVERY_INVENTORY.csv` records every recovered path, size, SHA-256 and source. After recovery, all 436 paths were compared: 430 exactly matched the baseline, six extant files differed and were retained; their hashes/sizes are in `audit1_working/WORKSPACE_BASELINE_DIFFERENCES.csv`.

I compared the restored files against Git blob hashes in the pushed GitHub branch. **113 files (47,443,790 bytes) are exact duplicates already tracked in the repository**; their paths are listed in `audit1_working/RECLONABLE_RECOVERY_DUPLICATES.txt`. I will remove only those local duplicate copies after this exact path/hash manifest and updated report are pushed and the remote ref is verified. The remaining six restored files (1,447,402 bytes)—historical v22 TeX/reference files and a submission ZIP—do not have the same tracked paths in that repo; they are being kept locally and remain recoverable from the retained hydration archive.

The apparently deleted probe-description file in the inspection checkout was restored from `HEAD`; three exact copies also existed elsewhere. No further absent paths relative to the supplied baseline archive remain. This does not establish that nothing was lost before the archive was created.

## GitHub preservation and cleanup

The user clarified that “repo” means GitHub, not Dropbox. I used the existing workspace GitHub PAT directly through a temporary credential helper; its value was never printed, copied to a new file, or added to Git. No Dropbox action was taken.

Audit 1 evidence and recovery records were pushed to `MIKEAA2020/metabolic-curvature-measure`, branch `audit/audit1-recovery-2026-12-01`. The final docs/duplicate manifest were pushed before local duplicate deletion. The remote ref was verified to match the pushed commit. The branch holds the Audit 1 adjudication/evidence package, definition-correct V8 outputs, clearly labeled superseded V8 outputs, diagnostics, V17 branch-stat reconstruction inputs/script/log, and recovery inventories. It does not modify the main branch or the manuscript.

The 555 MB reclonable inspection checkout was removed after remote verification. The exact 113 repository duplicates were removed after their manifest was pushed. The local Audit 1 evidence under `audit_package/audit1_working/`, the six non-repo v22 files, active manuscript/PDF, remaining project/reproduction materials, and `/tmp/arena-workspace/hydrate.zip` remain. No manuscript edit, PDF rebuild, checksum refresh, Dropbox sync, or other cleanup was performed.
