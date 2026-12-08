# Reproduce the v50 mathematical and certificate checks

## Version layout

`companion_v50_release/` contains:

- `companion_v50/`: main source, bibliography, supplement, figures,
  structural audit, compiled PDFs, and plain-text exports;
- `selector_gap_work/`: exact direct-LP verifier, v48 replay, v49
  tracking verifier, and saved exact summaries;
- `companion_v41/`: unchanged pinned model and certificate inputs used
  by the exact verifiers;
- `V50_AUDIT_INTEGRATION_REPORT.md`: disposition of the astra, v38,
  and older repository audit findings;
- `ENVIRONMENT_V50.md`: toolchain and build record;
- `SHA256SUMS_v50.txt`: release integrity manifest.

v49 and all earlier versions remain separate and are not overwritten.

## What v50 adds

1. A concise claim-preserving abstract of 239 prose words.
2. Aligned v50 source, checkpoint, supplement, bibliography, and
   availability identities.
3. An explicit polyhedral edge-detection lemma used by the generic
   lexicographic selector theorem.
4. Exact certificate quantifiers for the v46--v49 global claims.
5. A distinction between exact selector certificates and numerical
   solver realizations.
6. A checkable finite-depth tangent handoff criterion.
7. A pipeline-independence manifest and a stage-relative
   cross-engine agreement theorem.
8. A controlled-selector-intervention framework that supports
   algorithmic, not biological, causal conclusions.
9. Corrected strict-boundary low-growth adjudication and a general
   exact interval-propagation rule; historical aggregates without
   intervals are marked un-adjudicated.
10. A read-only structural audit and new release manifest.

The v49 exact final-time tracking theorem is retained unchanged:
$$
z_{\rm F,bio}(4T)-z_{\rm R,bio}(4T)
\le -\frac{286696402177}{10^{15}}
=-0.000286696402177<0
\qquad(K\ge5).
$$

## Requirements

- Python 3 with NumPy for loading the pinned binary64 reference and
  exact multiplier arrays.
- A TeX installation for rebuilding the PDFs.
- No LP solver is needed by the exact verifiers.

## Quick exact tracking check

From `companion_v50_release/`:

```sh
OPENBLAS_NUM_THREADS=1 python3 \
  selector_gap_work/verify_v49_global_tracking.py
```

The output is
`selector_gap_work/verified_v49_global_tracking.json`. The check
validates the 16-leaf v48 cover, exact release-box nesting, first- and
second-stage displacement budgets, rational exponential and smoothstep
bounds, and the strict tracked sign. The full v48 replay is preserved
as `verified_direct_selector_lp_joint_1e-2_replay_v49.json` and is
byte-identical to the saved v48 summary.

To regenerate the expensive direct-LP summary non-destructively, use a
temporary output path:

```sh
OPENBLAS_NUM_THREADS=1 python3 \
  selector_gap_work/verify_direct_selector_lp.py \
  --joint-stage-tolerance 1/100 \
  --output /tmp/verified_direct_selector_lp_joint_1e-2.json
```

## Release identity check

From `companion_v50_release/`:

```sh
python3 verify_release_v50.py
```

This checks the v50 source/supplement/bibliography identities, verifies
that the abstract remains below 250 prose words, confirms every main
input is present, and checks the saved exact tracking bound.

## Structural audit

```sh
cd companion_v50
python3 structural_audit_v50.py > structural_audit_v50_output.json
```

This checks labels, references, citations, figures, environment/label
coherence, appendix structure, and theorem-like proof adjacency. The
label/environment list is a screening heuristic, not a substitute for
proof review.

## Build the manuscripts

```sh
cd companion_v50
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50.tex
bibtex companion_categorical_v50
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50.tex
pdflatex -interaction=nonstopmode -halt-on-error companion_categorical_v50.tex
```

Repeat with basename `companion_categorical_v50_standalone` for the
self-contained source. Build the supplement with two `pdflatex` passes:

```sh
pdflatex -interaction=nonstopmode -halt-on-error illustrative_supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error illustrative_supplement.tex
```

The standalone source inlines all bridge files and can be audited as
one file. Both main variants produce 180 pages; the supplement produces
16 pages.

## Integrity manifest

From `companion_v50_release/`:

```sh
sha256sum -c SHA256SUMS_v50.txt
```

## Scope discipline

The exact selector-sign and final-time tracking results are scoped to
the pinned iML1515 `zwf--gnd` class at depth $1/8$, first-stage gap
$10^{-5}$, and conditional joint-stage gap at most $10^{-2}$.

The v50 finite-depth handoff is a criterion, not a fabricated
certificate for historical active sets. The pipeline-independence
manifest and controlled-selector intervention are reporting frameworks
for existing or future runs; they do not convert historical agreement
into independent biological validation.
