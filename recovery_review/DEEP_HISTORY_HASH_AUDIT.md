# Deep history and historical-hash recovery audit

## Method and scope

Read the entire supplied 3,699-line conversation export in sequential chunks, including embedded audit reports and the later workspace listing. In addition to the prior filename inventory, extracted every 64-hex SHA-256 string from the entire export and compared each to the files in the pre-cleanup `/tmp/arena-workspace/hydrate.zip` and all files in ZIP archives contained inside it (366 inner files). `history_hash_inventory.txt` records each reported hash, line number, and matches or absence in that image; `history_hash_audit.py` reproduces the scan while the temporary image and supplied history remain available. Hash matches establish byte identity, unlike matching a filename. The history is not a complete record of filesystem writes or past snapshots. Its 40-hex Git commit identifiers were not treated as SHA-256 files.

## Two previously missed historical source states recovered exactly

At the completion of finite-envelope pass 3, the v20 main and supplement were saved with hashes in the history. A subsequent RAF merit pass edited these same filenames in place, so the earlier bytes were absent from the pre-cleanup snapshot and its backup; the later backup had only the updated v20 files. This is a historical-version loss from ordinary in-place revision, not a demonstrated over-budget deletion.

I reversed the documented pass-4 changes using the surviving v19 and final v20 sources. Both reconstructed sources exactly match their reported SHA-256 values:

- `v20_pass3/companion_categorical_v20.tex`: `b4f635df46221f32d498895b62ac81328209abaaf900964428b5d828cc9dab99`.
- `v20_pass3/illustrative_supplement.tex`: `5f30807fce3875c85fdb42b20a5fa9be4b969dc4161231b2d0f7bc837f8305ca`.

`v20_pass3/reconstruct_sources.py` documents the reversal and checks both hashes. The recovered files are separate historical snapshots; the current v20/v21 manuscripts were not overwritten.

I rebuilt both PDFs from those verified source bytes and v20's bibliography and figures using pdflatex/BibTeX/pdflatex twice and two supplement pdflatex passes. The main is 94 pages; the supplement is 9 pages. The searched final logs show no undefined references/citations, duplicate-label, overfull-box or oversized-float warnings. These are **new builds**, not recovered original PDF bytes: their SHA-256 hashes differ from the original pass-3 PDF hashes in the export. Files are `v20_pass3/companion_categorical_v20_rebuilt.pdf` and `v20_pass3/illustrative_supplement_rebuilt.pdf`.

## Three existing v17 source checkpoints surfaced

The saved `companion_v17_checkpoint1_source_evidence.zip`, `...checkpoint2...zip`, and `...checkpoint3...zip` each contain a distinct `companion_categorical_v17.tex`. Those ZIPs were already present and backed up; I extracted their exact contained source bytes as separately named files in `v17_checkpoints/` for convenient access. They are not newly discovered budget losses and these checkpoint source hashes do not match the later pass hashes below. The checkpoint PDFs were also already present and backed up.

## Other historical states identified, but not recovered byte-for-byte

Among 53 distinct 64-hex SHA-256 values in the export, 20 matched files already in the pre-cleanup image or its nested ZIPs. Of the remaining 33, the two v20 pass-3 source hashes have now been exactly reconstructed. The other 31 reported hashes did not match any file scanned: 24 earlier in-place v17 source states, five v17 intermediate PDF states, and the original v20 pass-3 main and supplement PDFs. Their recorded hashes and history locations are listed as `NOT FOUND` in the hash inventory; that inventory was generated before the two source reconstructions, so its two v20 source entries are now superseded by the exact matches above.

These mismatches show that the historical byte states are not present in the scanned image or inner ZIPs; they do not show why. The conversation specifically directed in-place v17 edits between checkpoints, so ordinary overwriting is a plausible explanation, and it would be misleading to attribute these 31 absent historical byte states to workspace budget eviction. Their narrative findings and separate pass reports survive; three early v17 source/PDF checkpoints and the final v17 state also survive. The hash scan did not search every blob in the full remote Git history, other users' storage, or unknown files not mentioned in the export. Exact recovery of the unmatched hashes remains open.

## Earlier findings and exclusions

The history records a scratch build directory cleaned between turns and `neon_fresh.txt`, whose saved content survives; the prior recovery audit distinguishes these from proven budget loss. The old source checkout's tracked files can be re-cloned, but its missing local tree is not evidence that 2,070 user-created files were lost. The uploaded history contains a credential and is deliberately not uploaded to GitHub. No existing historical checkpoint or active manuscript was overwritten by these recoveries.
