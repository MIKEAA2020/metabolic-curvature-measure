# Deeper search for additional unbacked project material

## Main result

The previous gap supplement preserved 17 exact previously unmatched workspace files at GitHub commit `04cf7bb1fa977a3696b4ceb4108c60cbaf5d854f`, independently verified 20/20 including report and evidence. This deeper pass found no additional project source or historical byte state to recover. It did produce new verification records, retained with this report.

## Earlier main-manuscript branch

Downloaded all 229 blobs under `audit_package/v37_release/` from the separate branch package pinned at `431b6c5ab8fe01dbec2ada9d86cba996e18618af`; independently recomputed each Git blob SHA-1 and a SHA-256. All 229/229 matched their Git tree entries. This upgrades the earlier 3-file verification to a full package byte check; it is still a working package, not a claim of scientific validation. None matched the outstanding missing historical SHA-256 targets. Full per-file data: `V37_FULL_REMOTE_VERIFICATION.json`.

## Additional historical repository objects

A partial filtered clone of main history exposed 1,364 already downloaded Git blob objects. SHA-256 was computed by streaming all 628,644,841 uncompressed bytes, with no target hash matches. An attempted complete `rev-list --objects` traversal did not complete: lazy fetching exhausted temporary filesystem space during pack processing. `--missing=print` reported 2,041 missing object IDs from the resulting partial local set, so this is explicitly **not** exhaustive of Git history. The partial clone and incomplete packs are temporary copies of repository objects, not newly discovered original workspace work. Results: `partial_history_blob_hash_check.json`. No source material was deleted by this pass.

## Dropbox

Active searches for iML1515, stoichiometric, lshaped, holonomy, RAF, MOMA, flux, neon, iJO1366, Keio, glycolysis, projection, theorem and arxiv produced no matches. Deleted-item filename searches for metabolic, curvature and manuscript also produced none. Search indexing may be incomplete; the account root listing still exceeded the connector output limit. The filename search for zip returned 12 matches, predominantly imaging scans.

For a previously uninspected 606,595,242-byte `S09.zip`, used HTTP range reads to inspect the ZIP central directory without downloading the archive. Its 2,393 member names consisted of 1,186 HDR, 1,186 IMG, nine MAT and 12 extensionless entries, with no project-keyword filename matches. Inspected central directories of `scan1.zip` (283 members: 141 HDR, 141 IMG, one extensionless) and `structural.zip` (three members: one HDR, one IMG, one extensionless); no project-keyword filename matches. This is a filename/index check, not a scan of all member contents or all Dropbox archives. No Dropbox files were modified.

## Original uploads and credential

The original earlier history is byte-for-byte present in the independently verified workspace rescue archive. The newly supplied longer history has a verified redacted repository copy. For each of the two raw histories, a byte comparison confirmed that replacing exactly one Markdown-escaped occurrence of the known GitHub token with `[REDACTED GITHUB TOKEN]` produces the corresponding redacted copy exactly; no other byte changes. Original and redacted SHA-256 values and lengths are recorded in `REDACTION_EXACTNESS_CHECK.json`. Thus the newer original's full content apart from the already-preserved token is represented in the repository. The current hydration archive contains 1,085 files, all identical to current workspace files at the last check, including a credential file; it adds no unique project bytes.

A targeted scan of the raw uploads found no email-address, common token-format, private-key-header, credential-label or URL-credential patterns other than the known Markdown-escaped token. Such a pattern scan cannot establish absence of all sensitive information. Rather than create another permanent copy of a currently exposed credential, this pass did not add the raw longer history or the hydration archive to Git. The exposed token remains in the earlier raw rescue archive and Git history; expiration timing does not establish revocation. The user's statement that it will expire soon is noted, but status was not independently checked. The already-published redacted versions preserve the project content and the original earlier history is already archived.

## Remaining limits

The earlier 31 intermediate companion byte states and the specific later 831,142-byte v6 JSON remain unlocated. Searches cannot establish that no unrecorded file ever existed. Other Dropbox archive contents were not inspected and the incomplete Git traversal is not an exhaustive historical-object scan. `DEEP_RECOVERY_REPORT.md`, `DROPBOX_AND_CONTENT_LOSS_FOLLOWUP.md`, and `unique_recovery/UNBACKED_CONTENT_REPORT.md` preserve prior provenance. Before deleting any recoverable material, independently verify its backup.
