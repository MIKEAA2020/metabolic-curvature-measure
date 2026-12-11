# Reproduce the v51 working manuscript integration

## Status and source of truth

This is a working integration, not a submission-ready release. The v51
main source is `companion_v51_work/manuscript/companion_categorical_v51.tex`;
it carries forward the v50 source repairs, including the model-relative
causal-contrast definition and the abstract's explicit empty-set RAF
qualification. `V51_INTEGRATION_AUDIT.md` records the source comparison,
the repaired v51 bibliography-header identity, evidence-table checks, and
remaining limitations. The abstract is unchanged from v50 (249 prose
words by the same release-count rule); the new descriptive evidence is
integrated in the body rather than used to upgrade a causal or biological
claim.

The v51 additions are:

1. `manuscript/condition_dependent_evidence_v51.tex`: matched PRECISE
   deletion/module summaries, condition-level `cra` growth metadata, and
   a careful cross-readout summary from the archived E27 gene table.
2. `H_all_times_viability/`: exact rational weak-duality lower bounds
   for the reference-biomass relaxations and the associated conditional
   all-times viability theorem.
3. A refreshed seven-instance selector-face probe that reports
   “no alternate found in two probes,” not “unique.” The complete
   genome-wide rerun is separate and remains in progress; historical
   1,517-row outputs are not exact uniqueness certificates.

The current environment has no TeX engine. Therefore the generated
standalone source and exports can be checked, but v51 PDFs have not been
built. The checked-in PDFs in `companion_v50/` are prior-version
artifacts, not v51 builds.

## Refresh the PRECISE sidecar

This deterministic replay uses Python's standard library and the
already checked-in activity, metadata, annotation, and derived E27 tables.
It does not reprocess raw RNA-seq, microarray, or mass-spectrometry data.

```sh
python3 companion_v51_work/reanalyze_precise_omics_v51.py
python3 companion_v51_work/reanalyze_precise_omics_v51.py --check
```

The output has 1,380 rows: 15 exploratory matched deletion contrasts
multiplied by 92 iModulons. The matching rules, exclusions, input hashes,
all target-linked module summaries, metadata growth-rate notes, and the
limitations are recorded in the JSON. It computes no contrast-level
hypothesis tests or p-values. The E27 replay recomputes four correlations
from a derived per-gene CSV; it is not raw-data reprocessing.

## Refresh manuscript exports and structural screen

From the repository root:

```sh
python3 companion_v51_work/manuscript/sync_exports_v51.py
python3 companion_v51_work/manuscript/sync_exports_v51.py --check
(cd companion_v51_work/manuscript && python3 structural_audit_v51.py) \
  > companion_v51_work/structural_audit_v51_output.json
```

The structural screen reports zero unresolved references, citations, or
figure paths. It retains the v50 baseline heuristic warnings (21
label/environment-type warnings and one explicitly deferred theorem
proof); it is a screening tool, not a proof audit.

## Replay the H reference-biomass certificate

NumPy and SciPy are required for the H/E screens, and SymPy is required
for the synthetic C replay. The H rational checker uses saved solver
marginals only as candidates and reconstructs the LP data exactly before
applying sign clipping and finite-box residual correction. In the original
audit environment dependencies were under `/tmp/v51deps`; use a suitable
installed environment if that path is absent.

```sh
PYTHONPATH=/tmp/v51deps python3 \
  companion_v51_work/H_all_times_viability/screen_biomass_relaxation.py
PYTHONPATH=/tmp/v51deps python3 \
  companion_v51_work/H_all_times_viability/certify_reference_biomass_lower_bounds.py
```

The replayed certificate covers 16 leaf relaxations and records the
exact rational lower bound, uniform reference endpoint margin, input
hashes, and approximate solver dual gaps in
`H_all_times_viability/reference_biomass_exact_certificates_v51.json`.
The separate v41 exact leaf-coverage verifier must also be accepted;
the all-times conclusion remains conditional on the v49 displacement
bounds and constrained-tracking hypotheses.

## Other v51 checks

```sh
PYTHONPATH=/tmp/v51deps python3 \
  companion_v51_work/C_kinetic_realization/verify_synthetic_closure.py
PYTHONPATH=/tmp/v51deps python3 \
  companion_v51_work/selector_uniqueness/screen_lex_uniqueness.py
python3 -m py_compile \
  companion_v51_work/selector_uniqueness/screen_lex_uniqueness.py \
  companion_v51_work/selector_uniqueness/screen_genome_wide.py
```

The seven-case E panel performs two numerical objective probes per
instance. Finding no alternate is not a uniqueness certificate. The
full single-gene-knockout screen can be launched from the repository
root with:

```sh
PYTHONPATH=/tmp/v51deps python3 \
  companion_v51_work/selector_uniqueness/screen_genome_wide.py \
  --output-prefix \
  companion_v51_work/selector_uniqueness/refresh_20261207/genome_wide_screen_v51
```

The run writes progress to `refresh_20261207/genome_wide_screen_v51.jsonl`
and the completed summary to the sibling `.json`. This separate output
prefix preserves the archived full-screen files byte-for-byte. Until the
run finishes, the older full-screen files remain historical artifacts
with a legacy field name; consult
`selector_uniqueness/E_SELECTOR_UNIQUENESS_REPORT.md` for their status.

## Release identity and integrity checks

From the repository root, run the deterministic sidecar replay, regenerate
and check the manuscript exports, refresh the structural screen, then
validate the carry-forward audit and frozen-file hashes:

```sh
python3 companion_v51_work/reanalyze_precise_omics_v51.py --check
python3 companion_v51_work/manuscript/sync_exports_v51.py
python3 companion_v51_work/manuscript/sync_exports_v51.py --check
(cd companion_v51_work/manuscript && python3 structural_audit_v51.py) \\
  > companion_v51_work/structural_audit_v51_output.json
sha256sum -c companion_v51_work/SHA256SUMS_v51.txt
python3 companion_v51_work/verify_release_v51.py
```

The SHA-256 manifest excludes the changing `selector_uniqueness/refresh_20261207/`
progress and result files until that run is complete; the older full-screen
files are hashed as historical numerical artifacts, not uniqueness
certificates. The `verify_release_v51.py` checker reconciles the printed
PRECISE and cross-omics values against their sidecar sources and checks
the v50 abstract, model-relative definition, and 19 bridge inputs against
the preceding source.

## Build v51 PDFs when TeX is available

Build in a disposable copy, not in the preserved source folder:

```sh
build_dir=$(mktemp -d)
cp -a companion_v51_work/manuscript "$build_dir/manuscript"
cd "$build_dir/manuscript"
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v51.tex
bibtex companion_categorical_v51
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v51.tex
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v51.tex
```

Inspect the build log for unresolved citations/references, duplicate
labels, overfull boxes, and missing figures before treating the PDF as
verified. The v51 standalone source can be built similarly after its
standalone BibTeX pass. Do not replace v50 PDFs with a source that has
not been freshly compiled.

## Scientific scope

The existing-data additions support only a qualified, retrospective
statement about condition-dependent responses and model-relative
associations in the tested *E. coli* records. The matched PRECISE module
summaries are exploratory, small-arm descriptive contrasts; the
cross-omics correlations use an archived derived gene panel and are not
paired sample-level causal effects. Neither dataset supplies the
common-input, time-resolved sham/knockout/continued-knockout/restoration
arms required by the manuscript's causal contrast. The H result certifies
the biomass coordinate of the pinned reference class, not biological
kinetics.
