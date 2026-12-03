# Workspace recovery and space accounting — final status

## Size correction

My earlier “701 MB workspace” was a raw `du -sh /home/user` measurement, not the UI meter. It included a separate 555 MB inspection checkout. The UI displayed 194 MB when the user reported it; I cannot read whether the UI has refreshed or how its meter accounts for hidden/reclonable paths. **Current physical `/home/user` size is about 99 MB.** This is still not a direct reading of the UI quota meter.

The increase I caused was not a streaming-server effect: I ran no local server stream. I restored 48.89 MB from the local baseline ZIP and duplicated about 10 MB of evidence across two locations, taking the raw directory from about 643 MB to 701 MB. That was avoidable overhead; I should have removed repo-identical files as soon as I verified them.

## Recovery and deduplication

I compared the workspace to `/tmp/arena-workspace/hydrate.zip` (2026-12-01 baseline). Initially, 119 of 436 archive paths were absent (48,891,192 bytes). All were restored without overwriting existing files and recorded with sizes/SHA-256 in `audit1_working/WORKSPACE_RECOVERY_INVENTORY.csv`. After recovery, 430 paths matched the archive and six existing files differed; those six current versions were kept intact, with baseline/current hashes in `audit1_working/WORKSPACE_BASELINE_DIFFERENCES.csv`.

I then verified the 119 recovered files against GitHub Git-blob hashes. 113 were byte-identical at the same repo path (47,443,790 bytes); six more were byte-identical under alternate tracked paths. Their local/repo paths are recorded in `audit1_working/RECLONABLE_RECOVERY_DUPLICATES.txt`. **All 119 local duplicate copies have now been deleted only after the full path/hash manifest was pushed and the remote branch verified.** They remain reconstructible from the GitHub repo. The remaining six baseline/current differences were not overwritten; the hydration ZIP is retained as a local recovery source for their baseline versions.

The apparently deleted M3D probe-description file was restored from `HEAD`; three exact copies exist elsewhere in the workspace. No missing paths relative to the supplied baseline archive remain. This cannot rule out losses that predate the archive.

## GitHub preservation

Audit 1 evidence and recovery records are on `MIKEAA2020/metabolic-curvature-measure`, branch `audit/audit1-recovery-2026-12-01`. The final branch includes the adjudication/evidence package, corrected-definition V8 results, superseded outputs explicitly labeled as such, diagnostics, V17 reconstruction input/script/log, recovery inventories and the complete duplicate-path manifest. Its latest pushed commit is recorded in the companion status note. The latest verified remote commit is `c02342fe3f5039ee029ddb08a2e7ab9ae00dc21f`; the remote ref matched exactly. The main branch and manuscript were not changed.

The user’s existing GitHub PAT was read directly through a temporary credential helper; its value was never printed, copied into another file, or committed. The 555 MB inspection checkout was removed after the first evidence push. A temporary 173 MB no-checkout Git index clone remains in `/tmp` solely for the final remote-blob verification and will be removed after pushing this final status note. `/tmp/arena-workspace/hydrate.zip` remains (about 119 MB).

Dropbox: one read-only root-list request was made before the user clarified that “repo” means GitHub. No Dropbox files were uploaded, changed, or deleted; I will not use Dropbox further.

No manuscript edit, PDF rebuild, checksum refresh, main-branch update, or further workspace cleanup has occurred. Audit 1 remains in progress, and the four-audit joint implementation plan is still pending.
