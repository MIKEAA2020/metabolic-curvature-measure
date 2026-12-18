# Drafts index (independent-review material, not gate artifacts)

Written 2026-12-18. `proof_status/` is intentionally left empty for the
independent reviewer; these drafts live outside it.

| Draft | Content | Machine check | Status |
|---|---|---|---|
| `day_algebra_free_module_proof.md` | Day convolution algebra / free module, discrete strict-monoidal case; general case explicitly not claimed | `higher_optics/residual_composition_fixture.py` (2401 pairs, 97 compositions, all pass) | Draft, partial |
| `variance_and_coherence_audit.md` | Positivity/diamond preservation, coherence attenuation, three Fisher objects, Theorem VI decomposition | `drafts/verifiers/verify_variance_coherence.py` (all pass) | Draft, resolved (`7/32` = Astra fixture `q=3/10, r=2/5`) |
| `r6_finite_equalizer.md` | `L_cycle ≅ Fix(F)`: finite-set case (A) and contractive metric case (B), separated rigorously | analytic proof only | Draft, both cases proved |
| `verifiers/verify_phase2_ro_rri_r12.py` | R9 channel semantics, R11 three Fisher objects, R12 separation `2/9` and `F'(q) = -T5'(q4)/10` | self-checking, all pass | Draft verifier |
| `verifiers/verify_bayes_inversion.py` | V1: `(L∘K)†ₚ = K†ₚ ∘ L†_{Kp}` on K2,K3,K4,K6 and BA at rational points | self-checking, all pass (112 pairs, 56 BA compositions) | Draft verifier |
| `verifiers/verify_variance_coherence.py` | Positivity, coherence, Fisher objects (incl. `7/32`), Theorem VI | self-checking, all pass | Draft verifier |

## Honest limits

- The general monoidal homotopy-coend optic ∞-category, the general
  selected-feedback assembly, and the enriched Day-convolution comparison
  are **not** proved in these drafts. They remain pending the Day review.
- The general-R6 statement (arbitrary carriers, hidden residuals `P_i`,
  commuting squares) is not proved; only the finite-set and contractive
  metric cases.
- `proof_status/` stays empty until an independent reviewer promotes or
  rejects any of this material.
- The drafts were written by the same agent that ran the checks; they are
  not independent verification.

## Reproduce

Run from the root of this branch (no `companion_v53_work/` prefix needed here):

```bash
cd drafts/verifiers
python3 verify_variance_coherence.py
python3 verify_phase2_ro_rri_r12.py
python3 verify_bayes_inversion.py
cd ../..
cd higher_optics && python3 residual_composition_fixture.py
```

All scripts use only Python 3 standard library (`fractions`, `json`, `os`, `itertools`) — no pip installs or proof assistants required.
