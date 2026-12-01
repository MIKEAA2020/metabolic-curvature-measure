# v25 draft build record

## Successful build

A clean three-pass pdfLaTeX build of `journal_manuscript_v25_empirical_reconciliation_draft.tex` succeeded on 2026-12-01 with TeX Live 2025/dev after installing `texlive-latex-extra` and `cm-super-minimal` in the build environment. The command preloaded the `microtype` option `expansion=false` because this environment's Computer Modern setup otherwise raised `pdfTeX error (font expansion): auto expansion is only possible with scalable fonts`.

From `/home/user/audit_package`:

```bash
mkdir -p v25_build
for i in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error -file-line-error \
    -output-directory=v25_build \
    '\PassOptionsToPackage{expansion=false}{microtype}\input{journal_manuscript_v25_empirical_reconciliation_draft.tex}'
done
```

The successful PDF is `v25_build/journal_manuscript_v25_empirical_reconciliation_draft.pdf` (38 pages). The source was not modified to insert the build workaround.

## Verification and remaining warnings

- Three passes completed without fatal errors.
- Final pass: no undefined references and no unresolved citation warnings.
- Five overfull hboxes remain (maximum 8.72pt); a previous 95pt repository-URL overflow was corrected to a breakable `\\url`.
- Structural source check: braces and environments balance; no duplicate labels, undefined `\\ref`s, or unresolved citations.
- All 6 `\\includegraphics` targets exist at their relative paths.
- After adding the independently audited L-shaped two-parameter certificate, the source was rebuilt in three passes on 2026-12-01. The updated PDF remains 38 pages (`mutool info`); final pass has no unresolved references/citations and the same five overfull hboxes (maximum 8.72pt).
- The 16-triangle L-shaped certificate was independently rerun and passed. See `/home/user/v6_glc_o2_global_certificate_notes.md` and `/home/user/v6_glc_o2_lshaped_global_independent_check.json` for the scoped claim, numerical residuals, and audit record. The manuscript now claims globality only on `([2,5]×[9.25,22]) ∪ ([1,2.5]×[5,22])`, with fixed E22 bounds and solver tolerances. It explicitly disclaims the full `[1,5]×[5,22]` rectangle and other exchange bounds/environments. The updated source, PDF, certificate, witnesses, and independent report hashes are recorded in `v25_global_certificate_audit_manifest.sha256` (audit snapshot only, not a complete release manifest).
- This is a successful technical build of the draft, not final submission packaging. Number ledger, release checksums, public code/data deposit of v25 additions, and final figure/table adjudication remain outstanding.
