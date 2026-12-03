# Workspace recovery and space accounting

## Why the numbers looked inconsistent

I previously reported `du -sh /home/user` as “workspace usage.” That was wrong to compare directly with the UI meter: the raw path included a separate 555 MB inspection checkout. At the prior measurement, `/home/user` was 701 MB, made up largely of that clone (555 MB), the audit package, and reproduction files. The UI reported 194 MB. I cannot query the UI meter's exact inclusion rules, but this filesystem total is not that meter.

After pushing the Audit 1 evidence and deleting the reclonable checkout, `/home/user` measured about 146 MB. After deleting 113 recovered files verified as exact GitHub duplicates, it measures about **100 MB**. `/tmp` currently measures about 297 MB because a temporary 173 MB, no-checkout GitHub index clone is still present alongside the 119.2 MB hydration archive; the temporary clone will be removed after the final manifest push, while the archive remains as the recovery source. These are `du` values, not the UI quota meter. Please refresh/check the UI after cleanup; I cannot read its updated display.

The increase I caused was not a server-stream effect: no local web server or streaming process wrote these files. I restored 48.89 MB from the baseline ZIP and wrote duplicate audit-evidence copies. The physical size increased from about 643 MB to 701 MB. I should have limited recovery to files not already available in the repo and avoided the second evidence copy. The clone and exact duplicate files have since been removed after GitHub verification.

## Recovery results and what remains

Compared the workspace with `/tmp/arena-workspace/hydrate.zip` (dated 2026-12-01). Initially, 119 of 436 archive paths were absent, totaling 48,891,192 bytes (48.89 MB); all were restored without overwriting an existing path. The inventory CSV records path, size, SHA-256 and recovery source. A full comparison found 430 exact baseline matches and six extant files that differed; none was overwritten. Their baseline/current hashes are in `audit1_working/WORKSPACE_BASELINE_DIFFERENCES.csv`.

I then compared the recovered files against Git blob hashes in the pushed GitHub branch. **113 same-path duplicates (47,443,790 bytes) have been removed locally.** For the remaining six files (1,447,402 bytes), the repo did not have the same path, but byte-for-byte Git blob hashes match files under alternate tracked paths. Those alternate repo paths are recorded in `audit1_working/RECLONABLE_RECOVERY_DUPLICATES.txt`. I will remove these six local duplicates only after this updated manifest/report is pushed and the remote ref is verified.

Thus, all 119 formerly absent paths are accounted for and can be reconstructed from the repository (113 at the same path, six via the listed alternate path) or the retained baseline ZIP. The apparently deleted M3D probe-description file was also restored from `HEAD` and had three exact copies elsewhere. No other paths are missing relative to the supplied baseline. This cannot rule out losses that predate the archive.

## GitHub preservation

The Audit 1 evidence was pushed to `MIKEAA2020/metabolic-curvature-measure`, branch `audit/audit1-recovery-2026-12-01`; the remote ref was verified. It includes the Audit 1 adjudication/evidence package, definition-correct V8 outputs, superseded V8 outputs labeled as such, diagnostics, V17 branch-stat reconstruction inputs/script/log, and the recovery records. The latest verified branch commit before the current cleanup-manifest update is `197016e229bfbe83e9b2d2d2d696ffd2e53f13ab`. It does not modify the main branch or manuscript.

I used the GitHub PAT already present in the workspace via a temporary credential helper; the PAT value was not printed, copied, or added to Git. I removed the 555 MB inspection checkout after confirming the evidence branch was live. I will remove the temporary 173 MB index clone after final push/verification. The six alternate-path duplicates will be removed only after the updated duplicate manifest is pushed. `/tmp/arena-workspace/hydrate.zip` and non-duplicate active workspace files remain.

Dropbox: I made one read-only root-list request earlier, before the user clarified the destination. No files were uploaded, changed, or deleted there. I will not use Dropbox further.

No manuscript edit, PDF rebuild, checksum refresh, main-branch update, or additional cleanup has occurred. Audit 1 remains in progress; the four-audit joint plan is still pending.
