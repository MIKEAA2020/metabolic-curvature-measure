# Astra Independent Review Draft Index

This directory contains the corrected draft files and verifier scripts for the
independent review of the `drafts-for-independent-review` branch (Astra review
of `MIKEAA2020/metabolic-curvature-measure`). All files are self-contained and
use only Python stdlib (`fractions.Fraction`). No external dependencies.

## Directory structure

```
drafts/
├── day_algebra_free_module_proof.md     Corrected Day algebra / free-module proof
├── variance_and_coherence_audit.md      Corrected variance / coherence audit
├── r6_finite_equalizer.md               Corrected R6 cyclic / metric dynamics
├── INDEX.md                              This file
└── verifiers/                            Exact-rational verification suite
    ├── verify_variance_coherence.py
    ├── verify_r6_finite_metric.py
    ├── verify_phase2_ro_rri_r12.py
    └── verify_bayes_inversion.py
```

## Verifier execution order (minimum reproducible sequence)

```bash
python3 drafts/verifiers/verify_variance_coherence.py
python3 drafts/verifiers/verify_phase2_ro_rri_r12.py
python3 drafts/verifiers/verify_bayes_inversion.py
python3 drafts/verifiers/verify_r6_finite_metric.py
python3 higher_optics/residual_composition_fixture.py
```

All verifiers exit cleanly under `set -eu` with raised `AssertionError` (no
unconditional `True` success flags).

## Review disposition (excerpt)

| Artifact | Disposition |
|---|---|
| `day_algebra_free_module_proof.md` | REJECT → replaced with corrected proof |
| `variance_and_coherence_audit.md` | REJECT, subclaims accepted → replaced |
| `r6_finite_equalizer.md` | REJECT → replaced |
| `verify_variance_coherence.py` | REJECT as acceptance evidence → replaced |
| `verify_phase2_ro_rri_r12.py` | REJECT as acceptance evidence → replaced |
| `verify_bayes_inversion.py` | ACCEPT with positivity qualification |
| `verify_r6_finite_metric.py` | REJECT as acceptance evidence → replaced |

## Acceptance criteria (per plan §10)

- All verifiers exit cleanly under `set -eu` with raised exceptions.
- Three Fisher objects 8/7, 1/4, 7/32 are asserted as pairwise distinct and exact.
- Fixed-point Fisher factor ≈0.249441596874 asserted distinct from 7/32.
- ≈1.0045 does not appear as any claimed quantity.
- Day proof contains no `Q(e⊗d)` representable reduction, no variance reversal,
  no algebra isomorphisms, no strong-monoidality claim.
- R6 draft separates `L_cyc ≅ Fix(F)`, finite `P(F) = Per(F)`, and bounded-contraction
  singleton theorem with explicit boundedness hypothesis.
- Manifest count 92 reconciled; attestation excluded from manifest it authenticates.
- No existing file is changed; all actions recorded recommendations.
