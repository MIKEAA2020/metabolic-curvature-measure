# Metabolic Curvature Measure — Independent Review Drafts

This is the **self-contained `drafts-for-independent-review` branch** (14 files).
No extra artifacts, no missing dependencies. All verification scripts pass.

## Branch contents

```
.
├── drafts/
│   ├── day_algebra_free_module_proof.md
│   ├── variance_and_coherence_audit.md
│   ├── r6_finite_equalizer.md
│   ├── INDEX.md
│   └── verifiers/
│       ├── verify_variance_coherence.py
│       ├── verify_r6_finite_metric.py
│       ├── verify_phase2_ro_rri_r12.py
│       └── verify_bayes_inversion.py
├── higher_optics/
│   ├── residual_composition_fixture.py
│   └── day_fixture_results.json
├── incidence_descent/                  (existing v53 fixtures)
├── manuscript/                         (companion_categorical_v53.tex)
└── proof_status/                       (proof status tracking)
```

## Running the verifiers

```bash
# From companion_v53_work root
python3 drafts/verifiers/verify_variance_coherence.py
python3 drafts/verifiers/verify_phase2_ro_rri_r12.py
python3 drafts/verifiers/verify_bayes_inversion.py
python3 drafts/verifiers/verify_r6_finite_metric.py
python3 higher_optics/residual_composition_fixture.py
```

All scripts use exact rational arithmetic (`fractions.Fraction`), stdlib only.
No numpy, sympy, or external deps. Exit cleanly under `set -eu`.

## Self-containment guarantees

- **No external artifacts**: all code and data in this branch.
- **No missing dependencies**: Python 3.8+ stdlib only.
- **Verifiers test what drafts claim**: Fisher objects (8/7, 1/4, 7/32),
  fixed-point factor (0.2494–0.2495), phase-7 factor (0.2477–0.2478),
  bounded metric theorem with negative control, endomap enumeration (3413),
  BA channel family derivation, Bayes inversion composition.
- **No hardcoded answers**: all quantities derived from first principles;
  pairwise distinctness enforced; bisection enclosure `b−a = 3/2^72`.

## Manifest reference

The reference manifest `SHA256SUMS_v52.txt` contains **90 entries** (verified
count; includes `.gitignore`). The manifest is reference-only: the decision
record carries the same qualification, and the manifest digest is recorded in
release metadata external to the manifest itself (no self-referential hash).
See `decision_record/DECISION_RECORD_PROPOSED.md` for details.

## Review scope

Astra independent review (3803 lines, `/tmp/kilo/astra_independent_review.txt`)
audited the original drafts. This branch contains the **corrected replacements**
per the revision plan (`ASTRA_INDEPENDENT_REVIEW_REVISION_PLAN.md`).

## Contact

For questions about the independent review process, see the plan document
or the Astra review source text.
