# Further recovery investigation

## New recoverable historical content

The previous pass searched historical hashes and extracted the three exact v17 source checkpoints preserved inside source/evidence ZIPs. This pass inspected the seven preserved v16 checkpoint PDFs and extracted their rendered text using `pdftotext -layout`. All seven extracts differ, so they provide searchable records of distinct historical manuscript states:

- `v16_checkpoint_text/companion_categorical_v16_checkpoint.txt` (76-page input).
- `...checkpoint3.txt` through `...checkpoint8.txt` (78, 76, 77, 80, 80, and 80-page inputs, respectively).

These are new, lossy derived text files, not the original TeX sources. Original v16 checkpoint PDFs were already backed up and are identified by `v16_checkpoint_text/INPUT_PDF_SHA256SUMS.txt`. Equations, symbols and layout may extract incorrectly; use the PDFs as the authoritative visual records. The previously recovered v20 pass-3 sources remain the only additional historical states proved byte-identical via the hashes in the conversation. The v16 extracts do not match or recover the 31 previously unmatched v17/v20 SHA-256 byte states.

## Additional places examined

1. Examined all surviving v17 checkpoint ZIP inventories and other local archive/backup names. The three saved v17 source ZIPs and their separate source extracts were already accounted for; no additional standalone missing filename was found in those ZIPs. This does not establish there are no unmentioned historical files.
2. Reconstituted the **Git metadata only** of the old `contraction_source_repo` from the pre-cleanup temporary archive in `/tmp`, without overwriting the workspace. Its surviving Git object store contains 252 commits, 870 trees, and 12 blobs; the reflogs record only the original clone, not later local commits. SHA-256 checks of all 12 available blobs found two historical hash matches, the pinned iML1515 model and wild-type reference, both already preserved in `companion_v17/evidence/m4_step3/`. No missing manuscript-state hash was found in those local blobs. The partial object store is not the full remote repository, and uncommitted or never-stored files cannot be recovered from absent objects.
3. Examined the current GitHub history for `arena agent companion workspace`: the relevant changes begin with the placeholder and the later backup/recovery commits, not earlier manuscript-state commits there. This is a path-specific check, not an exhaustive scan of every blob in every branch or older path.
4. Checked currently accessible `/tmp`, `/mnt`, the Arena snapshot metadata and local workspace for additional checkpoint archives or source/PDF scratch builds. The current `omittedPaths`/`vanishedPaths` entries are empty, but those describe the latest scan, **not** the earlier over-budget event. The temporary archive dates from the start of the later cleanup turn; no pre-budget full manifest was found. The old scratch build was described in the chat as cleaned but its full original path and contents were not recorded.
5. Inspected revision patch scripts. Some contain exact inserted passages or replacement text and survive in v17, but arbitrary in-place changes are not all recorded as reversible patches. I did not fabricate complete old TeX files or claim a hash match from partial text.

## Status

The recovered v16 text extracts are useful for searching and comparison, and the v20 pass-3 TeX files are exact historical recoveries. The 31 reported v17/v20 historical hashes unmatched by the earlier complete snapshot/nested-ZIP scan remain unmatched; ordinary in-place revision is a possible cause and the record does not establish an over-budget cause. Exact additional recovery would require a prior workspace snapshot, source/PDF download saved elsewhere, previously uploaded checkpoint, or equivalent archival record. No evidence supports an exhaustive inventory of unnamed erased files.
