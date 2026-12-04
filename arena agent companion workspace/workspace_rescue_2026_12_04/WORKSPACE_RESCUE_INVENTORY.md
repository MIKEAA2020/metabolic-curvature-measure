# Workspace inventory, recovery and budget-control report

## Immediate finding

The previous snapshot exceeded its budget: its own `changes.json` recorded **262,307,834 bytes** before omission. It listed 47 omitted path groups, including the v26 PDF, model-data directories, historical evidence, audit artifacts and the large local Git checkout. Its `deletedPaths` list contained 280 entries. Those entries represent snapshot omissions/deletions, not proof that the files had already disappeared from the running sandbox.

**What was actually recoverable now:** all 1,421 files in the available `/tmp/arena-workspace/hydrate.zip` baseline were still present on disk when checked, and all 280 paths listed as deleted by the previous snapshot were also still present. The hydrate ZIP passed its CRC test. We also found the v26 PDF and model evidence that the snapshot listed as omitted. There were no `vanishedPaths` in that snapshot report.

**What cannot be established:** these checks cannot identify files that disappeared in an earlier reset and were never recorded in the available baseline, conversation memory, prior inventory or repository history. An earlier recovery report likewise noted that no complete pre-loss manifest existed. The old `v22_backup_worktree` Git pointer referenced missing snapshot-excluded cache metadata; its ordinary files were still present and have now been archived. Its Git metadata could not be reconstructed from that broken pointer, but historical repository commits remain available.

## Verified remote rescue

Before deleting local content, created 17 archives containing **1,745 regular files** from the manuscript versions, audits, historical recovery material, uploads, scratch investigations and the old v22 worktree. Every archived member was checked against the original file's SHA-256 and size. Secret credentials, Git metadata and generated cache directories were deliberately excluded; they are not manuscript artifacts and must not be uploaded.

Rescue commit: `624f05c94b9b048fcc04446e689cca6b6c4a139c` in `MIKEAA2020/metabolic-curvature-measure`, path:

`arena agent companion workspace/workspace_rescue_2026_12_04/`

**Independent verification:** all 17 archives and their manifest were downloaded from that pinned commit and SHA-256 checked: **18 of 18 matched**, including byte counts. The remote-verification details are in `WORKSPACE_RESCUE_REMOTE_VERIFICATION.json`; the member-by-member index and hashes are in `WORKSPACE_RESCUE_MANIFEST.json`.

The large `v23_remote_backup` was a working checkout, not a unique source archive. Before cleanup, all 217 of its working-tree files matched their Git-index blob identities, it had no untracked/ignored files, and the repository advertised the rescue commit on main. Its tracked v23–v26 manuscript backups remain in repository history. The archived v23–v26 directories also preserve their local logs and files that were not included in the earlier manuscript-only backups.

Previous known checkpoints include the initial complete safety backup `c981050fbe06032f3082b6b2bac6634fadedb728`, restored v22 `aa45d97ea8f50a466fe104ba7089de557fbde656`, and v23–v26 commits recorded in their individual revision reports and repository history. The present rescue is not a substitute for unknown files that were missing before those records existed.

## Local cleanup after verification

Removed the stale v22 working tree, old duplicated scratch trees, historical copies and nonessential large older-version assets only after their archived bytes were verified remotely. Retained locally:

- Complete active `companion_v26`, including PDF, TeX, figures, supplement, model inputs, numerical code and results.
- v21 and v22 complete local directories, including their original manuscript and supplement.
- Principal TeX/PDF versions and notes for v17, v19–v20 and v23–v25; nonessential assets for the pruned versions can be restored when needed.
- The substantive external audits and joint-review reports, uploads, this inventory, the rescue manifest and verification record.

The first cleanup removed 773 files totaling 102,481,370 bytes, including six disposable generated cache/broken-pointer files; all other removed files were verified against the remote-backed manifest before removal. The duplicated Git checkout is removed last, after this report and the restoration tool are also backed up. Without that checkout the measured workspace is approximately **82 MiB**, leaving meaningful headroom below the approximately 128 MiB snapshot limit. The exact snapshot accounting can differ slightly.

The v21 and v22 main TeX/PDF hashes were rechecked against their recorded originals. The v26 main files match the verified manuscript backup. v23–v25 principal TeX/PDF copies remain local and their full directories are available in the rescue archives.

## How to restore

Run the included standard-library utility:

```sh
python3 /home/user/restore_workspace_rescue.py --list
python3 /home/user/restore_workspace_rescue.py --restore companion_v17/evidence/m4_step3
python3 /home/user/restore_workspace_rescue.py --restore companion_v24
```

The utility fetches the relevant archive from the pinned rescue commit, verifies its SHA-256 and byte count, verifies each requested member against the manifest, and refuses to overwrite a different existing file without explicit `--overwrite`. It restores under `/home/user`. One file from the small metabolic scratch archive was restored from GitHub, SHA-256 checked, and then removed again as a successful end-to-end test.

## Operating rule going forward

Do not retain another full Git clone or duplicate complete version directories inside the persistent workspace. Use `/tmp` for temporary checkouts and downloads; keep the active manuscript and only necessary immediate evidence locally. Before cleanup, push and independently verify any unique outputs, then prune. Check workspace size and snapshot omission reports before ending a substantial work session.
