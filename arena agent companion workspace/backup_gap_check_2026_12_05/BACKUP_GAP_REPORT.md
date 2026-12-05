# Repository, workspace and temporary-storage gap check

## Scope and result

Compared current GitHub `main` at `484a9fdff051ecb4d8a3edb74c343a80d586b363` (recursive tree reported not truncated) with local `/home/user` regular files by Git blob SHA-1, and then with the independently verified rescue archive's per-file SHA-256 manifest. Excluded credential files, user-upload originals, hidden configuration, Git metadata, caches, symlinks and bytecode from this ordinary content comparison. No files were deleted.

Of 1,076 included current local files: 813 matched a blob in the current repository tree, 246 further matched a member of the independently verified rescue archive, and 17 did not match either. Content identity is checked regardless of repository path. The 17 are preserved alongside this report under `recovered_local_files/` in their original relative paths: one earlier tangent-analysis script; two recovery-investigation JSON records (one is an empty result); and 14 backup commit/verification records. The original script has absolute historical paths and is kept as an archival artifact, not represented as a currently portable program. Later tangent-analysis artifacts also exist in the repository.

The present `/tmp` environment contains a workspace hydration ZIP and its baseline manifests, plus scripts created for this check. All 1,085 files in the hydration ZIP matched the current workspace byte-for-byte; none were absent or changed at the time of comparison. The ZIP contains credentials and is not uploaded. No separate earlier temporary working directories survived in the present environment; consequently this check cannot establish their former contents. The comparison scripts created for this check are included as a reproducibility aid, with no token value embedded.

The session memory and earlier recovery notes record historical material whose exact original bytes are still unlocated, including 31 intermediate v17/v20 byte states and a later 831,142-byte `v6_glc_o2_lshaped_glpk_crosscheck_v26.json` state. They cannot be pushed as recovered originals. See `unique_recovery/UNBACKED_CONTENT_REPORT.md` and `recovery_deep/historical_hash_followup.json` for provenance and qualifications. A reported Dropbox search was partial; this check does not claim an exhaustive Dropbox inventory.

## Sensitive material

The local credential and two raw conversation/audit uploads containing that credential were not uploaded by this check. Their exact blobs were not found in the current repository tree, but an earlier verified rescue archive and/or Git history may already contain sensitive historical material. The credential was previously exposed and should be revoked; redacted history copies exist. A targeted pattern scan of the 17 supplemental files did not detect the known token or common token patterns; it is not a general guarantee against all private information.

## Interpretation

The counts are limited to accessible current files and known verified archive manifests; they do not prove every past intermediate file or previously lost `/tmp` file survived. The 17 supplemental files were identified by exact-content comparison, not by filename alone. After upload, the supplement itself should be independently verified against its repository commit.
