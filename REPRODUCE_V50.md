# Reproduce the v50 mathematical and certificate checks

## Repository layout and source of truth

The Git checkout root is the v50 release root. There is **no**
`companion_v50_release/` directory in the checked-in tree. The relevant
paths are:

- `companion_v50/`: v50 main and standalone TeX sources, bridge files,
  bibliography, supplement, figures, saved PDFs and structural audit;
- `selector_gap_work/`: exact direct-LP and tracking verifiers and their
  saved summaries;
- `companion_v41/`: pinned model and certificate inputs used by those
  exact verifiers;
- `verify_release_v50.py`: release identity and claim-scope checker;
- `companion_v50/verify_autopoiesis_contrast_v50.py`: replay of the
  analytic intervention counterexample margins (not a biological model);
- `V50_AUDIT_INTEGRATION_REPORT.md` and `ENVIRONMENT_V50.md`:
  audit dispositions and verification record;
- `SHA256SUMS_v50.txt`: release integrity manifest.

All commands below start at the repository root unless a subshell
changes directories. v49 and earlier release directories remain separate
and are not overwritten.

## What v50 adds

1. A concise claim-preserving abstract of 249 prose words, including the empty-set case for the maximal RAF.
2. Aligned v50 source, checkpoint, supplement, bibliography, and
   availability identities.
3. An explicit polyhedral edge-detection lemma used by the generic
   lexicographic selector theorem.
4. Exact certificate quantifiers for the v46--v49 global claims.
5. A distinction between exact selector certificates and numerical
   solver realizations.
6. A finite-depth handoff criterion that proves set-valued history
   equality only; a finite-depth sign additionally requires a uniform
   tangent-readout sign bound over the relevant history sets.
7. A pipeline-independence manifest and a stage-relative
   cross-engine agreement theorem.
8. A controlled-selector-intervention framework that supports
   algorithmic, not biological, causal conclusions.
9. Corrected strict-boundary low-growth adjudication and an exact
   interval-propagation rule; historical aggregates without intervals
   are marked un-adjudicated.
10. An explicit static flux-balance polyhedron including the degradation
    term and admissible food-input set, with kinetic realization kept as
    a separate requirement.
11. A read-only structural audit and release manifest.
12. A separation between the threshold-maintenance screen and a
    target-specific model-relative contrast. The latter requires a
    predeclared signed readout, a terminal knockout deficit, matched sham,
    continued-knockout and restoration trajectories under the same
    admissible input, sustained recovery on a terminal window, and a
    positive restoration advantage over continued knockout. It does not
    require threshold depletion and is not a biological autopoiesis verdict;
    existing network benchmarks do not implement this contrast.
13. A separate, retrospective PRECISE perturbation-omics audit using
    already-checked-in activity and metadata tables, plus a summary-level
    arithmetic replay of the archived E27 protein/transcript comparison.
    It is exploratory/descriptive, does not reprocess raw reads or spectra,
    and does not expand the manuscript's biological causal claims.

The retained v49 final-time tracking theorem is scoped to its pinned
selector class:

$$
z_{\rm F,bio}(4T)-z_{\rm R,bio}(4T)
\le -\frac{286696402177}{10^{15}}
=-0.000286696402177<0
\qquad(K\ge5).
$$

## Requirements

- Python 3; NumPy is needed for the full direct-LP replay.
- A TeX installation with pdfLaTeX and BibTeX is needed to rebuild the
  PDFs.
- No LP solver is used by the exact verifiers.
- `pypdf` is optional and is needed only for the independent page-count
  inspection described below.

## Synchronize the standalone and text exports

The main `.tex` file is the source of truth. From the repository root,
regenerate the self-contained TeX file and both body-only `.txt` exports
with:

```sh
python3 companion_v50/sync_exports_v50.py
python3 companion_v50/sync_exports_v50.py --check
```

The generator inlines each main-source `\input` for the standalone file
and extracts each body-only text export from the Introduction through the
last main-text section, excluding the declarations and ending with
`\end{document}`. It never changes the main source or any PDF.

## Release and saved-certificate checks

The standalone intervention-witness replay checks the scalar threshold/effect/rescue
inequalities, the already-returned oscillator, and the redundant-route null
case. It verifies only these elementary mathematical witnesses, not the
whole definition or biological kinetics.

From the repository root:

```sh
python3 companion_v50/verify_autopoiesis_contrast_v50.py
python3 verify_release_v50.py
sha256sum -c SHA256SUMS_v50.txt
```

## Reproduce the existing-data biological-context audit

This sidecar uses Python's standard library only. It validates all matching
fields from PRECISE metadata, computes the descriptive module-level contrasts,
rechecks four Pearson correlations from the archived E27 per-gene table, and
compares both generated outputs byte-for-byte with their saved versions:

```sh
python3 companion_v50/reanalyze_precise_omics_v50.py
python3 companion_v50/reanalyze_precise_omics_v50.py --check
```

The generated CSV has 1,380 rows (15 matched contrasts times 92 modules).
The JSON records input hashes, fixed exploratory contrast filters, excluded
mismatched candidates, effect definitions, and limitations. It computes no
contrast-level hypothesis tests or p-values. The E27 check reproduces
statistics from its saved gene-level CSV; it is not raw mass-spectrometry
reprocessing. Interpretation and evidence limits are in
`V50_EXISTING_OMICS_REANALYSIS.md`. This sidecar does not modify the v50 TeX
source and does not establish biological autopoiesis or intervention rescue.

To rerun the lightweight exact tracking check without overwriting the
saved release result:

```sh
OPENBLAS_NUM_THREADS=1 python3 \
  selector_gap_work/verify_v49_global_tracking.py \
  --output /tmp/verified_v49_global_tracking_v50_replay.json
cmp /tmp/verified_v49_global_tracking_v50_replay.json \
  selector_gap_work/verified_v49_global_tracking.json
```

The verifier checks the saved v48 leaf cover, exact release-box nesting,
first- and second-stage displacement budgets, rational exponential and
smoothstep bounds, and the strict tracked sign. The output is a replay of
the derived certificate, not a new direct-LP solve.

## Full exact direct-LP replay

This is the expensive check. It reconstructs the exact rows and replays
the 16-leaf cover; solver status is not used as proof. The output path
below keeps the saved summary untouched:

```sh
OPENBLAS_NUM_THREADS=1 python3 \
  selector_gap_work/verify_direct_selector_lp.py \
  --joint-stage-tolerance 1/100 \
  --output /tmp/verified_direct_selector_lp_joint_1e-2_v50_replay.json
cmp /tmp/verified_direct_selector_lp_joint_1e-2_v50_replay.json \
  selector_gap_work/verified_direct_selector_lp_joint_1e-2.json
```

## Structural audit

The audit uses paths relative to `companion_v50/`; redirect to a temporary
file so the saved audit output is not overwritten:

```sh
(cd companion_v50 && python3 structural_audit_v50.py) \
  > /tmp/structural_audit_v50_replay.json
cmp /tmp/structural_audit_v50_replay.json \
  companion_v50/structural_audit_v50_output.json
```

The audit screens labels, references, citations, figures,
environment/label coherence, appendix structure, and theorem-like proof
adjacency. Its label/environment checks are heuristics, not a proof
review.

## Build the manuscripts without replacing checked-in PDFs

Build in a disposable copy so generated PDFs and TeX auxiliaries do not
overwrite release artifacts:

```sh
build_dir=$(mktemp -d)
cp -a companion_v50 "$build_dir/companion_v50"
cd "$build_dir/companion_v50"

pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50.tex
bibtex companion_categorical_v50
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50.tex
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50.tex

pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50_standalone.tex
bibtex companion_categorical_v50_standalone
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50_standalone.tex
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50_standalone.tex

pdflatex -interaction=nonstopmode -halt-on-error illustrative_supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error illustrative_supplement.tex
```

The standalone TeX source inlines all bridge files and can be audited as
one source file. Inspect the resulting logs for unresolved references,
citations, multiply defined labels, and build errors before treating the
PDFs as verified outputs.

## PDF page-count record and current limitation

Independent inspection of the **checked-in PDF files** reads 180 pages
for each main manuscript PDF and 16 pages for the supplement (artifact
counts 180/180/16). The earlier `ENVIRONMENT_V50.md` build record said
that the two main sources produced 179 pages. Those records conflict:
the committed artifacts establish their own page counts, but without a
fresh TeX build they do not establish which page count a clean rebuild of
the current source produces.
The discrepancy and its evidentiary limit are recorded in
`ENVIRONMENT_V50.md`.

The current repair work changes the TeX sources after the saved PDFs were
created. No TeX engine is available in this review environment, so those
PDFs have **not** been rebuilt and must not be treated as renderings of
the repaired source. A TeX-equipped rebuild remains necessary to close
source-to-PDF parity and page-count verification.

## Integrity manifest

Run from the repository root:

```sh
sha256sum -c SHA256SUMS_v50.txt
```

## Scope discipline

The exact selector-sign and final-time tracking results are scoped to the
pinned iML1515 `zwf--gnd` class at depth $1/8$, first-stage gap
$10^{-5}$, and conditional joint-stage gap at most $10^{-2}$.

The finite-depth handoff is a history-correspondence criterion, not by
itself a finite-depth sign proof. A sign transfer requires a separate
uniform tangent-readout bound for all relevant forward/reverse history
pairs (or an explicitly narrower selector-specific result). The
pipeline-independence manifest and controlled-selector intervention do
not convert historical agreement into independent biological
validation. Static feasibility uses the declared degradation and input
balance; it does not imply kinetic realization without the stated
state/flux equality.
