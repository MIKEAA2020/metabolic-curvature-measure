# Recovery pass: project history and workspace

## Current active work

Compared every file in the independently downloaded GitHub verification manifests with the current local files. All 449/449 selector-proof files match commit `ec9509c60b9e3aeb497e23fb24f6705fcffe71d0`, and all 46/46 version 45 files match commit `55ff699e4e610c172becd5a31c47f1a4588c284b`. The active manuscript PDF, supplement, sources and proof artifacts are present. The removed 411 MB `repo_checkpoint` was a temporary Git checkout; the project files it staged are preserved in those verified remote commits and current directories. No claim is made that its temporary Git internals were restored byte-for-byte.

## Exact sources restored locally

`recovered_exact/` contains the two earlier v20 pass-3 source states, previously reconstructed and preserved in the repository. Their SHA-256 matches their recorded historical hashes exactly: `b4f635df46221f32d498895b62ac81328209abaaf900964428b5d828cc9dab99` (main) and `5f30807fce3875c85fdb42b20a5fa9be4b969dc4161231b2d0f7bc837f8305ca` (supplement). This restores local access; it is not a new discovery of formerly unbacked content. The earlier PDF rebuilds were new builds and not byte-identical original PDFs.

## Expanded Git history search

Cloned all four advertised branches with blob filtering into temporary storage; the object graph contains 425 reachable commits and 1,538 tree objects. Enumerated with `git rev-list --objects --all --missing=print` with lazy fetch disabled, then fetched and SHA-256-hashed all 4,808 distinct reachable blob objects, 1,717,479,122 uncompressed bytes, using streaming; no errors. The 34 historical inventory targets include the two already-reconstructed v20 sources, 31 other previously unmatched manuscript states, and the 831,142-byte v6 JSON. Only the two v20 sources matched. `git_all_reachable_hash_results.json` records this test. This is a full reachable-Git-blob content check for those branch tips, not a search of unreachable server objects, release assets, embedded archives or storage outside Git. Earlier independent scans of release/workspace archives are described in the retained reports; their scopes are not expanded by this result. Other past workspace data with no recorded target hashes cannot be ruled out.

A separate path-filtered scan covered v17/v20 manuscript and supplement paths and v6 cross-check filenames across all 425 commits: 45 distinct candidate blobs, yielding the same two matches. Its candidate inventory and hash results are preserved. Matches are content-based, not mere filename matches.

## Dropbox and temporary storage

Active and deleted Dropbox filename searches for `companion`, active `metabolic`, and deleted `categorical` returned no matches. Prior broader searches and archive central-directory checks are summarized in `DEEPER_SEARCH_REPORT.md`; they were not exhaustive searches of archive member contents or all Dropbox items. The root listing returned too much data for a complete visible result. No Dropbox content was changed. `/tmp/arena-workspace/changes.zip` was inspected by filename and holds current change-snapshot entries, not a demonstrated prior historical snapshot; other historical temporary workspaces are not available here.

## Unresolved and next recovery opportunities

The 31 intermediate source/PDF byte states and the specific v6 JSON remain unlocated; the historical audit notes that ordinary in-place overwriting is plausible for some, not proven budget eviction. There is no verified source from which to recover them exactly at present. Useful additional leads would be original local backups, earlier Arena session exports/snapshots, alternate Git hosting/branches not advertised by this repository, Dropbox folder links or archived copies, or another history export containing exact file contents. Matching the recorded SHA-256 is necessary to call a candidate an exact recovery. Research has not been resumed in this pass.

## Further sweep and preparation for safe pruning

- Rechecked both accessible temporary snapshot ZIPs: 836 top-level entries and no nested archives; no previously unmatched historical target was found. Four matches were duplicate copies of the two already recovered v20 sources. For non-hidden, non-sensitive snapshot entries, no file absent from both the current workspace and the current repository Git blob set was found. This is not a pre-budget snapshot. Temporary process logs were inspected by filename and hash; six distinct mathematical/replay logs are retained in the cleanup archive.
- Downloaded both public workspace release ZIPs, checked their published SHA-256 values, and hashed all 1,085 and 1,626 regular members respectively. Neither contained a target historical hash. No nested archives were identified by extension in these two releases.
- Searched all 26 ZIP/tar.gz blobs in the repository's current tree, including nested ZIP and tar.gz archives down to three layers, verifying each outer Git blob and hashing 2,572 entries. Only the same two previously reconstructed v20 sources matched; no other target was recovered. No archive read errors occurred. This does not cover unnamed archive formats or archives absent from current tree.
- Additional active/deleted Dropbox filename searches for `lshaped`, `v17`, `v20`, `crosscheck`, `workspace`, `tex` and `json` returned no matches; the shared-folder listing was empty. These searches depend on Dropbox indexing and are not exhaustive proof of absence.
- Prepared a removal manifest for the locally retained v40, v42 and v43 directories. For 94 files, their exact remote bytes were fetched again and SHA-256 checked against local content. The other 40 build files and six distinct temporary math logs are packaged in `older_build_extras.tar.gz`; every archive member was independently extracted and checked locally. The archive and this record must be uploaded and re-downloaded before any of these 134 files are removed. Version 21, version 44, version 45, the version 41 dependencies and selector work remain local.

Session memory supplies the names, tolerances and missing hashes documented in earlier audit records; it does not supply the lost file bytes. Search results do not prove that unknown material or earlier snapshots never existed. The incomplete historical recovery remains explicitly open pending new sources.
