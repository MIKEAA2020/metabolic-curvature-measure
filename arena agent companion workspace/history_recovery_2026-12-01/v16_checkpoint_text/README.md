# Searchable text extracted from preserved v16 checkpoint PDFs

These seven plain-text files were extracted with `pdftotext -layout` from the corresponding original checkpoint PDFs saved in the pre-cleanup snapshot and the GitHub workspace backup. They make the rendered historical states searchable without re-downloading roughly 30 MB of PDFs. `INPUT_PDF_SHA256SUMS.txt` identifies the exact preserved PDFs used.

This is a **partial, lossy recovery of readable rendered content**, not recovery of the original LaTeX source: equations, symbols, columns, line breaks, figures, citations and hidden metadata can be omitted, reordered or rendered imperfectly. Consult the original PDFs in the repository backup for authoritative visual comparison. The plain `checkpoint` name is retained as recorded; it should not be renumbered without verifying provenance. The seven extracts have distinct hashes.

The extraction does not recover the unmatched v17/v20 historical hashes listed in the deep-history audit. The PDFs were already preserved; this is an additional derived access format, not evidence of an over-budget deletion.
