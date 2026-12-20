# Metabolic Curvature Measure — Independent Review Drafts

This is the **`drafts-for-independent-review` branch**. It contains the
corrected drafts, verifiers, and supporting artifacts per the revision plan
(`ASTRA_SECOND_INDEPENDENT_REVIEW_REVISION_PLAN.md`).

## Branch contents

The branch contains 31 files, including 9 root-level convenience copies of
files that also exist under `drafts/` and `higher_optics/`:

```
.
├── README.md
├── INDEX.md (root copy)
├── day_algebra_free_module_proof.md (root copy)
├── r6_finite_equalizer.md (root copy)
├── variance_and_coherence_audit.md (root copy)
├── residual_composition_fixture.py (root copy)
├── day_fixture_results.json (root copy)
├── V52_ATTESTATION.json (root copy)
├── attestation/V52_ATTESTATION.json
├── decision_record/DECISION_RECORD_PROPOSED.md
├── manifest/SHA256SUMS_v52.txt
├── manuscript/companion_categorical_v53.tex
├── manuscript/companion_categorical_v53.pdf
├── manuscript/BUILD_RESOLUTION.md
├── drafts/
│   ├── INDEX.md
│   ├── day_algebra_free_module_proof.md
│   ├── variance_and_coherence_audit.md
│   ├── r6_finite_equalizer.md
│   ├── regression_checker.py
│   ├── verify_variance_coherence.py (copy)
│   ├── verify_phase2_ro_rri_r12.py (copy)
│   ├── verify_bayes_inversion.py (copy)
│   ├── verify_r6_finite_metric.py (copy)
│   └── verifiers/
│       ├── verify_variance_coherence.py
│       ├── verify_phase2_ro_rri_r12.py
│       ├── verify_bayes_inversion.py
│       ├── verify_r6_finite_metric.py
│       └── regression_checker.py
└── higher_optics/
    ├── residual_composition_fixture.py
    └── day_fixture_results.json
```

## Running the verifiers

```bash
# From the branch root
python3 drafts/verifiers/verify_variance_coherence.py
python3 drafts/verifiers/verify_phase2_ro_rri_r12.py
python3 drafts/verifiers/verify_bayes_inversion.py
python3 drafts/verifiers/verify_r6_finite_metric.py
python3 drafts/verifiers/regression_checker.py
python3 higher_optics/residual_composition_fixture.py
```

All scripts use exact rational arithmetic (`fractions.Fraction`), Python
3.8+ stdlib only — no numpy, sympy, or external dependencies. The five
verifiers plus the fixture and the regression checker pass as of the latest
commit and exit cleanly under `set -eu`.

## Verification scope

- **Verifiers test the stated finite fixtures**: Fisher objects (8/7, 1/4,
  7/32), fixed-point factor (0.2494–0.2495), phase-7 factor (0.2477–0.2478),
  bounded metric theorem with negative control, endomap enumeration (3413),
  BA channel family derivation, Bayes inversion composition, optic/Day
  agreement (2401 interface pairs), nonidentity-arrow variance, and
  noncancellative multiplicity.
- **No hardcoded answers**: all quantities derived from first principles;
  pairwise distinctness enforced; bisection enclosure `b−a = 3/2^72`.
- **Explicit limits**: the higher-optics fixture verifies support-level
  equality in a finite discrete free-word monoid — it does not verify the
  general Day/free-module theorem, general variance/naturality, or the
  general non-discrete higher-optics assembly. The decision record carries
  the same qualification.

## Manifests

- **`manifest/SHA256SUMS_v52.txt`** is the **historical v52 reference
  manifest** (90 entries, commit `597b5e8`). It is reference-only and
  describes the original v52 source tree, not this branch's contents.
- **`manifest/SHA256SUMS_branch.txt`** is the manifest of the actual
  updated branch (this branch's visible files).
- The manifest digest is recorded in release metadata external to the
  manifest itself (no self-referential hash).
  See `decision_record/DECISION_RECORD_PROPOSED.md` for details.

## Review scope

The Astra second independent review audited the updated drafts. This branch
contains the **corrected replacements** per the revision plan
(`ASTRA_SECOND_INDEPENDENT_REVIEW_REVISION_PLAN.md`), including:

- corrected Day-algebra variance convention (`E = V^op x V`);
- separated discrete word-monoid fixture and Cartesian `Set` case;
- actual composed-matrix cycle-transmission check (replacing the
  tautological assertion);
- fixed-point phase-indexed invariance (replacing normalization-only);
- fresh-source vs sequential BA channel reconciliation;
- explicit module-map objects, Day unit diagrams, nonidentity-arrow
  variance action, and noncancellative multiplicity in the fixture.

## Contact

For questions about the independent review process, see the plan document
or the Astra review source text.
