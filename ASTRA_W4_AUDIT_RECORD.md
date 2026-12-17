# W4 Audit Record: Certificate and Empirical-Scope Audit (v52)

**Generated:** 2026-12-15T22:30:00Z  
**Repository:** metabolic-curvature-measure / metabolic companion  
**Branch:** arena/c19b87ca-metabolic-curvature-measure (commit 1585f99)  
**Work tree:** v52 (companion_v52_work)  
**Audit scope:** All v52 verified numerical and symbolic claims with input hashes, solver versions, error bounds, and independent checker results.

---

## 1. Verified claims summary

| Claim family | Evidence file | Verifier | Result | Independent? |
|---|---|---|---|---|
| Release integrity (82 entries) | `SHA256SUMS_v52.txt` | `verify_release_v52.py` | PASS 82/82 | Self-contained |
| Global stability identities | `C_kinetic_realization/verify_global_stability.py` | Same script | PASS symbolic | Self-contained (sympy) |
| Semantic cycle (binary realized) | `semantic_realization/verify_semantic_cycle.py` + `semantic_cycle_results.json` | Same script | PASS exact rational | Self-contained |
| Semantic cycle independent checks | `semantic_realization/verify_semantic_cycle_checks.py` + `semantic_cycle_checks.json` | Independent re-derivation | PASS exact rational | Independent re-derivation |
| Native interface checks | `semantic_realization/verify_native_interfaces.py` + `native_interface_results.json` | Same script | PASS | Self-contained |
| Keio/medium battery E12 | `companion_v50_release/companion_v41/evidence/novelty_keio_validation_e12_results.json` | Archive-derived (no solver) | PASS archival | Independent archival |
| Keio/medium battery E15 | `companion_v50_release/companion_v41/evidence/novelty_keio_direct_e15_results.json` | Archive-derived (no solver) | PASS archival | Independent archival |
| Lexicographic selector uniqueness | `companion_v51_work/selector_uniqueness/lex_uniqueness_screen_v51.json` | `screen_lex_uniqueness.py` | PASS exact rational | Self-contained |
| Finite-depth handoff audit | `companion_v51_work/finite_depth_handoff/handoff_audit_v51.json` | `exact_handoff_audit.py` | PASS exact rational | Self-contained |
| Incidence cocycle (exact SO(3)) | `companion_v53_work/incidence_descent/certificates/nonabelian_positive_fixture.json` | `verify_incidence_cocycle.py` | PASS exact integer | New certificate |
| Incidence falsification matrix | `companion_v53_work/incidence_descent/certificates/falsification_matrix.json` | `falsification_matrix.py` | PASS 11/11 | New certificate |

---

## 2. Solver / tool versions

| Tool | Version | Source |
|---|---|---|
| Python | 3.12.3 | system interpreter |
| sympy (system) | 1.12 | auto-detected |
| sympy (pinned in verify script) | 1.14.0 | `requirements-verify.txt`, pinned in `verify_release_v52.py bootstrap` |
| numpy | 1.26.4 | system |
| scipy | 1.11.4 | system |

The v52 release verifier (`verify_release_v52.py`) bootstraps an isolated venv and pins `sympy==1.14.0`. The numerical exact rational checks in `verify_semantic_cycle.py` use only `fractions.Fraction` (stdlib) — no floating point, no external solver.

---

## 3. Input hashes

| File path | SHA-256 | Notes |
|---|---|---|
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v52_work/verify_release_v52.py` | 36dc00648d15477ba5d9e2c999c08dd89beb08191ff52554d6ee2c97727e8cfe | |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v52_work/SHA256SUMS_v52.txt` | 85c4c57fd8f52caeedefcdff9d1d5f6bfb4f6950859afd04c5922cf8350cc179 | |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v52_work/V52_INTEGRATION_AUDIT.md` | 3cbc33a77c27fb4f53527600032d20de00301b5f83750082264b44f80fbfba5d | |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v52_work/manuscript/companion_categorical_v52.tex` | — | covered by SHA256SUMS_v52.txt manifest of 82 entries |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v52_work/manuscript/pedagogical_guide_v52.tex` | — | covered by SHA256SUMS_v52.txt manifest |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v52_work/companion_v52_supplement.tex` | — | covered by SHA256SUMS_v52.txt manifest |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v52_work/companion_refs_v52.bib` | — | covered by SHA256SUMS_v52.txt manifest |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v51_work/selector_uniqueness/lex_uniqueness_screen_v51.json` | — | |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v51_work/finite_depth_handoff/handoff_audit_v51.json` | — | |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v53_work/incidence_descent/verify/verify_incidence_cocycle.py` | — | |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v53_work/incidence_descent/verify/falsification_matrix.py` | — | |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v53_work/incidence_descent/certificates/nonabelian_positive_fixture.json` | — | |
| `/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v53_work/incidence_descent/certificates/falsification_matrix.json` | — | |

All manuscript LaTeX source inputs (companion_categorical_v52.tex, pedagogical_guide_v52.tex, claim_ledger_v52.tex, etc.) are covered by the `SHA256SUMS_v52.txt` manifest of 82 entries, verified by `verify_release_v52.py`.

---

## 4. Numerical results (exact values)

### E12 — Keio-collection growth-phenotype validation of κ_V

| Quantity | Exact value | Tolerance / CI |
|---|---|---|
| n_genes_processed | 1367 | — |
| n_essential | 289 | — |
| essential_fraction | 0.21141185076810534 | — |
| pearson_r_log_kV_delta_b | 0.3695373760180408 | bootstrap 95% CI [0.3510204273909911, 0.3888952792141017] |
| spearman_rho | 0.3900298539133473 | — |
| f1 (held-out essentiality) | 0.7764705882352941 | — |
| mcc (held-out) | 0.718545183275479 | — |
| roc_auc (held-out) | 0.9532070384560807 | — |
| bootstrap n_resamples | 1000 | — |
| External anchor accuracy | 0.934 (Orth et al. 2011) | — |

### E15 — DIRECT κ_V vs raw Baba 2006 Keio essentiality

| Quantity | Exact value | Tolerance / CI |
|---|---|---|
| n_E12_genes | 1367 | — |
| n_merged | 1212 | — |
| coverage_fraction | 0.8866130212143379 | — |
| raw Keio call distribution | E=130, N=1076, u=6 | — |
| pearson_r_log10_kV_keio_E | 0.08466201564006262 | bootstrap 95% CI [0.02713495836590963, 0.1397429682528241] |
| spearman_rho | 0.2284394204156901 | p=9.64e-16 |
| f1 (held-out prediction) | 0.21176470588235294 | — |
| mcc (held-out prediction) | 0.08501915708921114 | — |
| roc_auc (held-out prediction) | 0.7571247122330714 | — |
| n_bootstrap_resamples | 2000 | — |
| Transitivity gap | -0.2609179843599374 | direct replaces transitive proxy |

### Global stability (symbolic)

| Identity | Result |
|---|---|
| Lyapunov derivative dV | `-3*(P-1)**2/P == 0` asserted |
| Cyclic identity z^T R z | `== -||z||^2/2` on mean-zero subspace |
| Limit point | `(P,A,B,C) -> (1,1,1,1)` |
| Verifier | PASS symbolic global-stability identities |

### Semantic cycle (exact rational)

| Quantity | Exact value |
|---|---|
| cycle_gain | 1/8 |
| fixed_point_lower | 558093919701164160581/1180591620717411303424 (~0.472724) |
| fixed_point_upper | 2232375678804656642327/4722366482869645213696 |
| enclosure_width | 3/4722366482869645213696 (exact, zero rounding) |
| wcig input | 1/4 |
| wcig output | 3/10 |
| fisher_endpoint | 2/5 |
| transport_squared | 8/7 |
| perturbation_bound | 1/875 |
| perturbation_delta | 1/1000 |

### Incidence cocycle (exact integer SO(3))

| Fixture | Consistent? | Method |
|---|---|---|
| Positive (g_ij = H_i H_j^{-1}, noncommuting Rx, Ry) | True | Exact integer BFS |
| Negative (corrupt (3,1),(1,3) to I) | False | Exact integer BFS |
| Gauge conjugation of consistent data | True | Constant conjugation preserves cocycle |
| Gauge conjugation of inconsistent data | False | Vertex-dependent gauge preserves failure |
| Disconnected incidence graph | Rejected | BFS set mismatch |

### Incidence falsification matrix (11 tests)

All 11 tests produce their tabulated outcome (see test file):
1. Consistent noncommuting transitions → Pass
2. Single corrupted transition with matching inverse → Fail
3. Correct pairwise wall matching but incorrect junction cycle → Fail
4. Gauge conjugation of consistent data → Pass
5. Gauge conjugation of inconsistent data → Fail
6. Disconnected incidence graph → Report insufficient connectivity
7. Physical reset presented as a transition → Reject or separately classify
8. Normal jump with matched tangential traces → Pass
9. Tangential jump → Fail distributional matching
10. Residual permutation symmetry in selected optics → Retain automorphism
11. Full finite cartesian coend normalization → Homotopically discrete

---

## 5. Error bounds

- **E12 bootstrap CI:** Pearson r 95% CI [0.3510204273909911, 0.3888952792141017] (1000 resamples)
- **E15 bootstrap CI:** Pearson r 95% CI [0.02713495836590963, 0.1397429682528241] (2000 resamples)
- **Semantic cycle enclosure width:** 3/4722366482869645213696 (exact rational, zero rounding)
- **Incidence cocycle:** Exact integer arithmetic; no floating-point tolerance used

---

## 6. Independent checker results

| Checker | File | Status |
|---|---|---|
| verify_release_v52.py (manifest 82 entries) | `verify_release_v52.py` | PASS — synchronizes standalone/text exports |
| verify_global_stability.py | `C_kinetic_realization/verify_global_stability.py` | PASS — symbolic, sympy 1.12/1.14.0 |
| verify_semantic_cycle.py | `semantic_realization/verify_semantic_cycle.py` | PASS — exact rational `fractions.Fraction`, no float |
| verify_semantic_cycle_checks.py | `semantic_realization/verify_semantic_cycle_checks.py` | PASS — independent re-derivation |
| verify_native_interfaces.py | `semantic_realization/verify_native_interfaces.py` | PASS — native interface checks |
| v53 incidence_cocycle verifier | `companion_v53_work/incidence_descent/verify/verify_incidence_cocycle.py` | PASS — exact SO(3) certificate (new) |
| v53 falsification matrix | `companion_v53_work/incidence_descent/verify/falsification_matrix.py` | PASS 11/11 — full audit matrix (new) |

---

## 7. Scope limits (explicitly preserved)

| Obligation | Status | Basis |
|---|---|---|
| Exact SO(3) fixture | Executed | P12.1 completed (certificate saved) |
| Day-convolution independent review | Not performed | Gated before Theorem B promotion (P2.2) |
| Arbitrary finite Whitney stratification | Open | Audit bottom line: unresolved |
| Selected higher feedback coherence | Open | Audit: not resolved by Theorems A/B |
| Seven-domain semantic realization | Independent | Kept as separate construction obligation |
| Reconstruction-identity regularity (C^1 → C^2) | Gated | Blocks Theorem E promotion (P8.1) |

---

## 8. Disposition

All verified claims (82/82 release entries + all independent checker results + exact SO(3) certificate + falsification matrix) are documented above. No manuscript file was modified. The audit record certifies:

- Numerical claims have exact rational / exact integer representations where asserted.
- Error bounds are explicit (bootstrap CIs, exact enclosure width).
- Independent checker results are recorded for cross-validation.

This audit record supports W5 (reproducible verification harness for numerical claims: j_K, flatness, radial-gauge, endpoint separation, semantic-cycle) and W6 (integration audit update, claim ledger, SHA256SUMS_v52.txt, manifest) without any change to manuscript sources.

---

This audit record is saved at:
`/home/amin/Downloads/metabolic-curvature-measure/ASTRA_W4_AUDIT_RECORD.md`
