# v50 verification environment and artifact provenance

## Current source-review environment (2026-12-07)

- OS: Linux
- Python: 3.11.2
- Temporary validation packages: NumPy 1.26.4 and pypdf 5.1.0 under
  `/tmp/v50deps`; neither is vendored in the repository.
- No `pdflatex`, `bibtex`, `tectonic`, `latexmk`, or `pdfinfo` executable is
  available in this review environment. No TeX engine is available here;
  the repaired TeX sources therefore have not been built.

### Exact certificate replays

The v49 derived tracking verifier completed with:

```text
PASS exact release nesting and v48 selector certificate
PASS first-stage displacement budget 6.986663764362179
PASS second-stage displacement budget 4.698664786350445
PASS tracking error bound 7.1527971359911e-05
PASS tracked global endpoint sign -286696402177/1000000000000000 ~ -0.000286696402177
```

Its temporary replay was byte-identical to
`selector_gap_work/verified_v49_global_tracking.json`.

The full v48 direct-LP replay also completed under NumPy 1.26.4. It checked
all 16 leaves with exact rational bounds, returned the exact exhaustive
upper bound
`-358296402177/1000000000000000 < 0`, and its temporary JSON was
byte-identical to
`selector_gap_work/verified_direct_selector_lp_joint_1e-2.json`. No LP
solver status was used as proof; numerical arrays only reconstruct the
pinned rational inputs and candidate multipliers. In the latest comparison
pass, a fresh background rerun completed all 16 leaves after the initial
180-second wait had elapsed. Its temporary JSON was byte-identical to the
saved summary (SHA-256
`898fbb09737f6b3a754c856f072e20648dbbac51ec39bbb29d4607f87b75b793`).
The earlier one-shot command had been killed at its timeout; the background
completion supersedes that incomplete attempt. No LP input or verifier code
changed.

### Current structural audit

The saved output in `companion_v50/structural_audit_v50_output.json` was
regenerated from the current source. It reports:

- 12,827 main-source lines, 519 labels, and 795 references (the audit parser counts the terminal empty line record);
- zero missing references, wrong-type references, cited keys absent from
  the bibliography, missing figures, or theorem-like environments without
  a following proof (one terminal-coalgebra proof is explicitly deferred
  to the appendix);
- 197 orphan labels and 16 uncited bibliography entries, retained as
  cleanup candidates.

The label/environment coherence list is a screening heuristic. It includes
unlabeled remarks and nested equation labels; those entries are not by
themselves proof defects. This audit is not a substitute for mathematical
proof review.

## Earlier TeX build record (historical source snapshot)

An earlier v50 environment record reported Python 3.12.3, NumPy 1.26.4,
and pdfTeX 3.141592653-2.6-1.40.25 under TeX Live 2023/Debian. It stated
that the main and standalone sources then built to 179 pages each and the
supplement to 16 pages after the pdfLaTeX/BibTeX/pdfLaTeX sequence, with no
unresolved references or citations and no multiply defined labels. It also
noted that the source did not load `mathrsfs`; the missing `rsfs10.tfm`
therefore did not block that earlier build. These are historical build
claims, not results for the repaired source in this review.

## Checked-in PDF artifacts and current limitation

Independent inspection of the **checked-in PDF files** reads 180 pages for
each main manuscript PDF and 16 pages for the supplement (180/180/16).
Extracted text from those saved artifacts contains no literal `??`. This
inspection verifies only the page counts and text markers in the PDFs as
stored; it does not reconcile the earlier 179-page build record.

The current TeX source has been edited since those PDFs were produced. No
TeX engine is available in this review environment, so the checked-in PDFs
have not been rebuilt and must not be represented as renderings of the
repaired source. A TeX-equipped rebuild, with logs and page counts checked
in a disposable build directory, remains necessary to close source-to-PDF
parity. See `REPRODUCE_V50.md` for the commands and the explicit artifact
caveat.

## Current source and release checks (2026-12-07)

- The export generator's `--check` mode passed for the standalone TeX and
  both body-only text exports.
- `python3 -m py_compile` passed for the release checker, export generator,
  structural auditor, v49 tracking verifier, direct-LP verifier, the
  intervention-witness replay, and the new existing-omics reanalysis.
- `verify_autopoiesis_contrast_v50.py` passed the scalar threshold/effect/
  rescue-margin replay, the already-returned oscillator counterexample,
  and the redundant-route null case. These checks validate the elementary
  examples, not the general model or any biological mechanism.
- `reanalyze_precise_omics_v50.py` ran and then passed `--check`: 15
  condition-matched PRECISE deletion contrasts, 12 target genes, 1,380
  contrast-by-module CSV rows, and 3 metadata-driven candidate exclusions.
  The activity effects are descriptive; no contrast p-values were computed.
  The script also recomputed four Pearson correlations from the archived
  E27 per-gene CSV and matched the saved summary n/r values. The strongest
  transcript/protein comparison remains M3D transcript $r=+0.419$ ($n=365$)
  versus Schmidt triplicate-proteome $r=-0.083$ ($n=366$; saved 95% bootstrap
  CI $[-0.188,+0.033]$). This checks a derived table, not raw spectra.
  The PRECISE analysis is not an independent validation or an autopoiesis
  test; no new wet-lab work was done or required for this scoped elevation.
- The fresh structural audit matches the saved JSON: 12,827 main-source
  lines, 519 labels, and 795 references (including the terminal empty
  line record), and zero missing references,
  wrong-type references, uncited keys, missing figures, or theorem-like
  environments without proof. One proof is explicitly deferred; 197 orphan
  labels and 16 uncited bibliography entries remain cleanup candidates.
- The v49 tracking replay and full 16-leaf v48 direct-LP replay were
  rerun in this comparison pass; both temporary outputs were byte-identical
  to their saved summaries. The tracking endpoint upper bound is
  `-286696402177/1000000000000000`; the distinct direct-LP endpoint bound
  is `-358296402177/1000000000000000`.
- `verify_release_v50.py` passed with a 249-prose-word abstract, the scoped
  source/export/audit checks, the paired-intervention scope guards, the
  existing-omics replay, and 1,013 manifest records.
  `sha256sum -c SHA256SUMS_v50.txt` passed all 1,013 records.

These checks cover source scope, reproducibility and file integrity; they
do not replace a fresh TeX build, independent mathematical review of every
claim, or biological validation.
