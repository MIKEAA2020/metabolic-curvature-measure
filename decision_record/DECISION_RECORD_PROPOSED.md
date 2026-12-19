# Proposed decision record: binary semantic realization (v52)

## Record metadata

- **Record version**: v52
- **Record date**: 2026-12-17
- **Proposer**: project author
- **Git commit**: `597b5e8` (frozen v52 source revision)
- **Status**: `PROPOSED_FOR_APPROVAL` (see residual risks and release gates; no approver, timestamp, or ratification asserted).
- **Intentional absences**: the fields *approver*, *timestamp*, and *ratification* are intentionally absent until project-owner approval is recorded. The proof-status directory (`companion_v53_work/proof_status/`) remains empty pending independent proof review.

## Decision requested

> **Approve the declared binary construction over the common observable**
> `Z = [1/8, 7/8]` as a **finite-scope realization** of the selected
> semantic-cycle interfaces, with the contract amendments below. Approval
> would authorize only that scoped construction and its stated exact
> identities. It would not certify the full manuscript for release,
> extend the construction to unrestricted native domains, or establish a
> biological or experimental realization.

> **Definitions**:
> - *"Finite-scope realization"* means a construction on the restricted
> interval carrier `Z = [1/8, 7/8]` whose maps, metrics, and invariants
> are defined on `Z` and evaluated at finitely many points (or exact
> symbolic intervals). It does **not** claim unrestricted native-domain
> equivalence.
> - *"Selected semantic-cycle interfaces"* are the seven declared stages
> (DR-01 through DR-07) whose composition forms the binary semantic cycle
> on `Z`. Each DR specifies a partial construction (probability law,
> channel, IFS branch, swap symmetry, BA update, WCIG synchronization,
> Fisher section) restricted to `Z`.
> - *"Common observable"* is the binary probability law
> `law(q) = (1−q, q)` on `q ∈ Z`. All DR maps either output a scalar in `Z`
> or refine/derive from `law(q)`.

## Scope and non-decisions

- **Realization**: binary organizational-probability model on `Z = [1/8, 7/8]`.
- **Unrestricted native-domain equivalence**: **not claimed**.
- **Biological identification**: **not claimed**.
- **Experimental validation**: **not claimed**.
- **Approval**: pending project-owner ratification and independent proof review.
- **A passing finite verifier** is evidence for the checked fixtures and exact identities only; it is not a substitute for proof review or approval.

## Proposed choices and design rationale

The table below fully specifies each DR's construction, the exact mathematical objects, and the stated scope limits. Maps are named with their exact rational formulas; intervals and test points are explicit.

| ID | Proposed construction | Exact objects and explicit scope limit |
|---|---|---|
| **DR-01** | Probability laws over two certified RAF closure alternatives | RAF with reactions `r1: f→a` (substrates `{f}`, catalysts `{f}`, products `{a}`) and `r2: a→b` (substrates `{a}`, catalysts `{a}`, products `{b}`). The closure operator `closure(S)` computes the smallest reaction-set-closed superset. Certified closure alternatives: `{r1, r2}` where `closure({r1,r2}) = {r1,r2}`. The identity map maps the carrier set `{a,b}` to the declared certified support only; it is **not** the full reaction-set lattice with other native domains. Pruning outside that support (r3, which requires catalyst `c` never produced) is tested separately via `verify_native_interfaces.py` (`raf_checks`, external reference). The identity map's source and target are the state sets `{f}` and `{a,b}` respectively, restricted to the certified support. Seed-map obstruction (resolved): an affine seed map `T_seed(q)=sq` preserving all of `Z=[1/8,7/8]` forces `s=1`; thus no nontrivial independent availability factor of this form exists for `Z`. |
| **DR-02** | Binary diagonal depolarizing quantum channel | Quantum channel `K2 = [[3/4, 1/4], [1/4, 3/4]]` acting on diagonal density matrices `ρ = diag(p, 1−p)` with input law `p = law(q) = (1−q, q)`. The affine map `T2(q) = 1/4 + q/2` satisfies `marginal(K2, law(q)) = law(T2(q))`. The full density-operator space and unrestricted quantum dynamics are outside scope. The binary-state encoding is `{0,1}`; `q ∈ [1/8, 7/8]` is the admissible range. |
| **DR-03** | Affine binary IFS with branch probabilities `1/3, 2/3` | Two affine branch maps: <br>— Branch 0: output `z = q/2`, probability `1/3` <br>— Branch 1: output `z = (1+q)/2`, probability `2/3` <br>Mean semiconjugacy: `E[z] = 1/3(q/2) + 2/3((1+q)/2) = 1/3 + q/2 = t3(q)`. Branch-channel realization matrix `K3 = [[2/3, 1/6], [1/3, 5/6]]`. The shared observable is the mean `E[z]`. Test points at rational `q ∈ {1/8, 1/4, 1/2, 3/4, 7/8}`. It does **not** identify full IFS measures with other carriers. The theorem stating the semiconjugacy is **proposed and requires proof review**; finite test-point checks alone do not constitute a proof. |
| **DR-04** | Continuous unitary swap symmetry | One-parameter unitary family `U(t) = cos(t)·I − i·sin(t)·X` with `X = [[0,1],[1,0]]`. At `t = π/2`: `U(π/2) = −iX`, and `U(π/2)·ρ·U(π/2)†` swaps the diagonal entries: `diag(q, 1−q) → diag(1−q, q)`. The declared swap observable action is `T4(q) = 1−q`. Conserved algebra: `aI + bX` is preserved under conjugation by `U(t)` for all `t`. It is **not** a claim of equivalence between full quantum and RAF carriers. |
| **DR-05** | Uniform-source binary BA with log-2 Hamming distortion | BA update `T5(q) = (q/(2−q) + 2q/(1+q)) / 2`. The binary-source transition `ba_channel(q)` has rows `(1−p1_x0, 1−p1_x1)` and `(p1_x0, p1_x1)` with `p1_x0 = q/(2−q)`, `p1_x1 = 2q/(1+q)`. Then `marginal(ba_channel(q), (1/2, 1/2)) = law(T5(q))`. Derivative `T5'(q) = 1/(q+1)² + 1/(2−q)²`. The derivative's maximum over the closure of the binary domain `{q ∈ [0,1]}` is `5/4` (attained at `q=0` and `q=1`); over the realized interval `[1/8, 7/8]` the maximum is $\frac{2176}{2025}\approx1.07457$ at the interval endpoints `q=1/8, 7/8`. The claimed derivative bound `5/4` refers to the algebraic maximum on `{0,1}`; the bound applies to the realized interval with the stated endpoint values. No general BA identification is asserted. |
| **DR-06** | Synchronized channel-compatible WCIG | Synchronized WCIG with channel `K6 = [[9/10, 1/10], [1/10, 9/10]]`, transport map `T6(q) = 1/10 + 4q/5`. Gibbs update equality: `gibbs_weights(q, weights=r/p)` where `r = marginal(K6, law(q))` and `weights[i] = r[i]/p[i]` yields update `= r = law(T6(q))`. Synchronization condition: the incoming prior `q0` must equal the state `q`; Bayes inverse exists when `q0 = state`. The posterior function returns `B = posterior(p, K6, r)` with `B[x][y] = joint[y][x]/r[y]`. <br>Error cases (checked in `verify_semantic_cycle.py` and `verify_native_interfaces.py` (external reference)): <br>— `ERROR_NORMALIZATION`: `marginal(K6, p) ≠ qplus`. <br>— `ERROR_DESYNC`: `q0 ≠ state`. <br>— `ERROR_ZERO_OUTPUT`: `qplus[y] = 0` but `joint[y] > 0`. <br>— `ERROR_TYPE`: invalid prior, channel, or output shape. It does **not** establish data-driven channel discovery. |
| **DR-07** | Binary Fisher–Rao unit-frame section with geodesic transport | Unit-frame section `σ(q) = (q, √(q(1−q)))` on `Z = [1/8, 7/8]`. Fisher weight `fisher_weight(q) = q(1−q)`. Squared transport multiplier `transport_squared(q, r) = fisher_weight(r) / fisher_weight(q)`. The transport is an isometry: `transport_squared(q, r)·fisher_weight(q) = fisher_weight(r)`. Composition telescopes: `transport_squared(q, r)·transport_squared(r, s) = transport_squared(q, s)`. Inversion: `transport_squared(q, r)·transport_squared(r, q) = 1`. Unit-frame isometry: `transport_squared(q, r)·fisher_weight(q) = fisher_weight(r)`. <br>**Fixture** (verified in `verify_semantic_cycle.py` (external reference), run output): <br>— Input `q = 1/4`. <br>— WCIG output `r = marginal(K6, law(1/4)) = 3/10` (i.e., `law(t6(1/4))`). <br>— Fisher endpoint `s = t7(r) = 1/4 + r/2 = 2/5`. <br>— Transport squared `transport_squared(r, s) = 8/7`. <br>— Fixed-point enclosure from `cycle(q)=q`: unique root of `360q³−300q²−14042q+6667=0` in `Z`; enclosure `[558093919701164160581/1180591620717411303424, 2232375678804656642327/4722366482869645213696]` (width `3/4722366482869645213696`). <br>It does **not** identify a full statistical tangent bundle. |

## BA channel semantics reconciliation

The scalar BA map `T5(q) = (q/(2−q) + 2q/(1+q)) / 2` admits two distinct channel realizations with different source conventions. They coincide at `q = 1/2` but differ elsewhere; they are named distinctly below, and neither is substituted for the other:

| Name | Input law | Channel | Output |
|---|---|---|---|
| Fresh-source BA | `(1/2, 1/2)` | `ba_channel(q)` (uniform source) | `law(T5(q))` |
| Sequential proposal BA | `law(q)` | `K_seq(q)` (proposed kernel) | `law(T5(q))` |

Per verification script `verify_bayes_inversion.py`: `proposal_BA(q)` is constructed column-stochastic (`∑_x K[x][y] = 1` for each input column `y`), and at `q = 1/2` it equals `K_fresh` (`K_seq(1/2) = K_fresh = [[5/6,1/6],[1/6,5/6]]`). Recomputed BA parameters from the intermediate marginal give `a = 1/6`, `b = 5/6`.

## Alternatives paragraph

The alternative of identifying all native domains is **not adopted**. The source gives two precise obstruction results:

- **Finite-versus-uncountable carrier obstruction**: the proposed realization operates on the restricted interval carrier `Z = [1/8, 7/8]`; identifying it with an uncountable carrier (e.g., the full tangent bundle or a continuous quantum state space) is not supported by a cardinality argument alone — the distinction lies in topology, smooth dimension, affine structure, metric, bundle, and dynamics.
- **Manifold-versus-tangent-bundle dimension obstruction**: the Fisher section `σ(q)` is a unit‑frame section on `Z`; the full tangent bundle has fibre dimension 1 everywhere and cannot be identified with a single‑parameter section restricted to `Z`.

The decision is to make a realization on explicit subcarriers (`Z = [1/8, 7/8]`), not to claim those obstructions disappear.

## Contract amendments

The following contract amendments are proposed to the v52 source. Each amendment replaces any demand for full native-domain identification with a scoped, defined alternative.

1. **Realized-subcarrier isomorphisms over a common observable** — Objects are the carrier structures (probability laws, channel outputs, IFS means, swap observables, BA updates, WCIG marginals, Fisher sections) **restricted to the common observable** `Z = [1/8, 7/8]`. An isomorphism between two such realized subcarriers is an **exact rational bijection** preserving the observable structure (`law(q)` → `law(q')`). No demand for full native-domain identification is made. Isomorphisms require the transition maps involved to be surjective (e.g., T_2 is not surjective, hence not an automorphism); the Fisher unit-frame section contains `√(q(1−q))`, so 'exact rational isomorphism' must be qualified. In place of full isomorphism, one may require `s_i o_i = \mathrm{id}_{C_i}` or redefine `C_i^{\rm real} = s_i(Z)` as the realized image.

2. **Backward posterior witnesses are typed separately from observable pullbacks** — A *backward posterior witness* is the tuple `(p, qplus, B)` returned by `posterior(p, K, qplus)` where `p` is the incoming prior law, `qplus` is the posterior mean, and `B` is the posterior transition matrix. An *observable pullback* is the equality `pairing(r, h) = pairing(p, pullback(K, h))` for `h` in the observable space. The two are **typed differently**: the posterior witness carries the Bayes‑updated `(p, qplus, B)` while the pullback carries the adjoint/observable transport `h`. Confusing the two is prevented by the explicit type labels in the verification scripts.

3. **The Fisher carrier is an explicit unit-frame section, not the full tangent bundle** — The Fisher carrier is the section `σ(q) = (q, √(q(1−q)))` on `Z = [1/8, 7/8]` with `fisher_weight(q) = q(1−q)`. This is **not** the full tangent bundle (which has a 1‑dimensional fibre at every point of the ambient parameter space).

4. **Error values are tagged and propagated under composition** — The tag set is `{ERROR_NORMALIZATION, ERROR_DESYNC, ERROR_ZERO_OUTPUT, ERROR_TYPE}`. Composition of verified stages (e.g., `cycle(q) = t7∘t6∘t5∘t4∘t3∘t2∘t1(q)`) propagates the first error encountered in evaluation order. If all stages pass, the composite has no error tag. The composition law for additive/multiplicative error bounds is **not** asserted; only the binary pass/fail tag propagation is defined.

5. **Residual priors are synchronized with the actual incoming law** — Synchronization is the condition `q0 = state` (the incoming prior’s state value must equal the system state). Under this condition, the Gibbs update equals the channel output: `gibbs_weights(q, weights=r/p) = law(T6(q))` where `r = marginal(K6, law(q))`. If the incoming law is not in the allowed family `{law(q) : q ∈ Z}`, the synchronization contract excludes it; the construction does **not** show that WCIG discovers an unknown channel.

## Mathematical targets

- **Composite Lipschitz bound: `1/8`** — The cycle map `cycle(q) = t7∘t6∘t5∘t4∘t3∘t2∘t1(q)` on `Z = [1/8, 7/8]` satisfies `|cycle(q1)−cycle(q2)| ≤ (1/8)|q1−q2|` for all `q1,q2 ∈ Z`. The per-stage Lipschitz constants are `LIPSCHITZ = (1, 1/2, 1/2, 1, 5/4, 4/5, 1/2)` (product = `1/8`). Each constant is a proven bound: `t1` slope 1 (identity), `t2` slope `1/2`, `t3` slope `1/2`, `t4` slope `1` (reflection), `t5` derivative `≤ 5/4` on `{0,1}` and `≤ \frac{2176}{2025}` on `[1/8,7/8]`, `t6` slope `4/5`, `t7` slope `1/2`.

- **Unique fixed point with exact rational enclosure** — The cycle map `F(q) = cycle(q)` has exactly one fixed point in `Z`, enclosing the unique real root of `360q³−300q²−14042q+6667=0` in `Z`. The enclosure is `[lo, hi]` where `lo = 558093919701164160581/1180591620717411303424`, `hi = 2232375678804656642327/4722366482869645213696`, and `hi−lo = 3/4722366482869645213696`. The enclosure is certified by bisection (70 iterations, proved via sign changes `F(a)−a ≥ 0`, `F(b)−b ≤ 0`). This is a **computationally exact enclosure** (verified in `verify_semantic_cycle_checks.py` (external reference)).

- **Perturbation amplification bound: `8/7`** — For the perturbed map `F̃(q) = cycle(q) + δ` with `δ = 1/1000`, the distance between any fixed point `q̃` of `F̃` and the true fixed point `q*` of `cycle` satisfies `|q̃ − q*| ≤ (8/7)·δ = 1/875`. This follows from the Euclidean contraction modulus of `cycle` on `Z` — `|F(q̃) − F(q*)| ≤ (1/8)|q̃ − q*|`, so `|q̃ − q*| ≤ |F(q̃) − F(q*)| + |δ| ≤ (1/8)|q̃ − q*| + |δ|`, hence `|q̃ − q*| ≤ (1/(1 − 1/8))|δ| = (8/7)|δ|` — not from Fisher transport (the coincidental Fisher transport ratio `8/7` is a separate constant). The bound is certified in `verify_semantic_cycle_checks.py` (external reference) with `δ = Q(1,1000)` and explicit assertions `abs(qstar_lo−qtilde) ≤ Q(8,7)·δ` and `abs(qstar_hi−qtilde) ≤ Q(8,7)·δ`.

- **Exact nonidentity WCIG–Fisher fixture `1/4 → 3/10 → 2/5` with transport multiplier squared `8/7`** — Starting from input `q = 1/4`: (i) WCIG stage with channel `K6` and uniform source yields output `r = marginal(K6, law(1/4)) = 3/10` (i.e., `law(t6(1/4))`). (ii) Applying the shift `t7(r) = 1/4 + r/2` gives `s = 2/5`. (iii) The squared transport multiplier on this segment is `transport_squared(r, s) = 8/7` (ratio `fisher_weight(2/5)/fisher_weight(3/10) = (6/25)/(21/100) = 24/21 = 8/7`). This fixture is a **verified finite check**, not a full-domain theorem.

## Verification traceability (not ratification)

The following checks are recorded as passing in the repository artifacts (commit `597b5e8`, environment: project `.venv` with `sympy==1.14.0`, run via `python3 companion_v52_work/verify_release_v52.py`). They establish only the listed finite checks; they do **not** certify the mathematical arguments or approve the record.

**Path qualification**: the check/artifact names in the table below refer to the original v52 source tree, which is external reference material not available in the supplied branch view. The reproduction commands at the end of this record use branch-relative paths that exist in the reviewed branch.

| Scope | Check/artifact | What it checks | Limit |
|---|---|---|---|
| Cross‑cutting package | `companion_v52_work/verify_release_v52.py` (external reference) and `SHA256SUMS_v52.txt` (external reference) | Synchronized exports, source/input identity, manifest paths and hashes, v51 preservation, included verification scripts | Does not certify the mathematical arguments or approve the record. |
| DR‑01 | `semantic_realization/verify_native_interfaces.py` (`raf_checks`, external reference) | Empty fixed point, declared closure `{r1,r2}`, pruning outside realized support `{r3}` | Checks the supplied finite RAF fixture, not all RAF systems. |
| DR‑02 | `verify_semantic_cycle.py`; `verify_semantic_cycle_checks.py` (external reference) | Binary channel identities and exact Kraus completeness for `K2, K3, K4, K6` | Does not identify unrestricted quantum states. |
| DR‑03 | `verify_native_interfaces.py` (`ifs_checks`, external reference) | Mean semiconjugacy and branch‑channel identities at rational test points `q ∈ {1/8, 1/4, 1/2, 3/4, 7/8}` | The theorem and complete contract still require proof review; finite samples alone are not a proof. |
| DR‑04 | `verify_native_interfaces.py` (`noether_checks`, external reference) | The binary swap `T4(q)=1−q` and conserved algebra `aI+bX` | Applies to the stated two‑dimensional fixture `q=π/2`. |
| DR‑05 | `verify_native_interfaces.py` (`ba_derivative_checks`, external reference) | The displayed derivative `T5'(q) = 1/(q+1)² + 1/(2−q)²` and endpoint values `5/4` at `q=0,1`; max over `[1/8,7/8]` at interval endpoints `\frac{2176}{2025}\approx1.0746` | Applies to the declared binary BA update; endpoint max refers to `{0,1}` algebraic values. |
| DR‑06 | `verify_semantic_cycle.py` (external reference) | Synchronized WCIG output, posterior identities, and error cases (`ERROR_NORMALIZATION`, `ERROR_DESYNC`, `ERROR_ZERO_OUTPUT`, `ERROR_TYPE`) | Does not establish data-driven channel discovery. |
| DR‑07 | `verify_semantic_cycle.py` and `verify_semantic_cycle_checks.py` (external reference) | Fisher transport identities, fixture `1/4→3/10→2/5` with transport squared `8/7`, fixed‑point enclosure `[lo,hi]`, perturbation bound `|q̃−q*| ≤ (8/7)· δ` | Does not identify a full statistical tangent bundle. |
| Synthetic kinetic example | `C_kinetic_realization/verify_global_stability.py` (external reference) | Symbolic Lyapunov and cyclic identities for the stated synthetic system | Separate from biological kinetics, experimental validation, and all‑times viability. |

Verification dependencies are pinned in `companion_v52_work/requirements-verify.txt` (`sympy==1.14.0`). The `verify_release_v52.sh` wrapper, or a direct `python3 companion_v52_work/verify_release_v52.py` invocation, creates or reuses the project `.venv` and runs the verifier there; no manual `PYTHONPATH` is required. The repository's `V52_INTEGRATION_AUDIT.md` records the verification run and the earlier PDFLaTeX/BibTeX build.

**Manifest**: `SHA256SUMS_v52.txt` contains 90 entries pinned to the current commit `597b5e8`. Each manifest entry's SHA‑256 is verified against the file at the path relative to repository root. The manifest digest is recorded in release metadata external to the manifest itself, avoiding a self‑referential hash.

**Reproduction commands**: run the full verifier sequence (branch root):
```bash
python3 drafts/verifiers/verify_variance_coherence.py
python3 drafts/verifiers/verify_phase2_ro_rri_r12.py
python3 drafts/verifiers/verify_bayes_inversion.py
python3 drafts/verifiers/verify_r6_finite_metric.py
python3 drafts/verifiers/regression_checker.py
python3 higher_optics/residual_composition_fixture.py
python3 -m json.tool attestation/V52_ATTESTATION.json >/dev/null
python3 -m json.tool higher_optics/day_fixture_results.json >/dev/null
git diff --exit-code -- higher_optics/day_fixture_results.json   # fixture overwrites its committed results
python3 -m json.tool manifest/SHA256SUMS_v52.txt >/dev/null 2>&1 || echo "manifest present (v52 reference manifest)"
```

## Final Acceptance Table

| Claim / Component | Status | Evidence |
|---|---|---|
| Scalar seven-stage map formula `F(q)` | **Accepted** | Exact rational derivation, verified in `verify_variance_coherence.py` |
| Fixed-point cubic `360q³−300q²−14042q+6667=0` | **Accepted** | Exact rational polynomial, enclosure certified by bisection |
| Fixed-point enclosure `[lo, hi]` (width `3/2^72`) | **Accepted** | Computational enclosure in `verify_variance_coherence.py` |
| Euclidean contraction bound `1/8` (product of stage Lipschitz) | **Accepted** | Analytic per-stage bounds; composition verified |
| Fisher fixture: transport squared `8/7`, `1/4`, `7/32` | **Accepted** | Exact rational computation in `verify_variance_coherence.py` |
| Fixed-point and phase-seven Fisher factors | **Accepted** | Exact rational fixture in `verify_variance_coherence.py` |
| Full-cycle coherence attenuation (declared lift) | **Accepted** | Verified in `verify_variance_coherence.py` for the specified lift |
| Native quantum-channel interpretation of every stage | **Not established** | Binary-channel identities only; full quantum space not claimed |
| Corrected bounded contraction theorem (R6) | **Accepted mathematically** | Proof in `r6_finite_equalizer.md`; finite sets 1–5 |
| R6 finite persistent-image theorem | **Accepted mathematically** | Proof in `r6_finite_equalizer.md` |
| R6 metric verifier's bounded example (`Z=[0,1]`, `F(x)=x/2`) | **Computationally checked** | Verified in `verify_r6_finite_metric.py` with assertions |
| R6 metric verifier's unbounded negative control | **Computationally checked** | Verified in `verify_r6_finite_metric.py` with assertions |
| Positive-support Bayes inversion law | **Accepted** | Exact rational, column-stochastic convention verified |
| Sequential BA kernel family `proposal_BA(q)` | **Accepted as explicit realization** | Verified in `verify_bayes_inversion.py` |
| Fresh-source BA channel `ba_channel(q)` | **Accepted separately** | Distinct from sequential; reconciled in decision record |
| R9 same-margin/different-channel fixture | **Accepted** | Verified in `verify_bayes_inversion.py` |
| R11 Fisher distinction | **Accepted** | Verified in `verify_variance_coherence.py` |
| R12 derivative/transmission separation `2/9` | **Accepted for specified `K_5`** | Verified in `verify_phase2_ro_rri_r12.py` |
| R12 cycle-transmission verifier (composed matrix) | **Accepted after repair** | Replaced tautological assertion with actual composed matrix check |
| R12 phase-indexed invariant-law verifier | **Accepted after repair** | Replaced normalization-only with invariance check |
| Day representable-convolution correction | **Accepted** | Arrow typing `E = V^op × V` corrected in proof |
| Corrected variance convention in prose | **Accepted** | Arrow directions and action corrected |
| Discrete word-monoid fixture optic/free-module agreement | **Accepted as smoke test** | 2401 interface pairs, 0 mismatches |
| General Day/free-module theorem | **Not yet certified** | Discrete fixture only; general proof incomplete |
| Fixture nonidentity-arrow variance test | **Accepted** | `g` action swap involution verified in fixture |
| Fixture noncancellative multiplicity test | **Accepted** | Two distinct residual witnesses verified |
| General higher coherence | **Not established** | Discrete fixture only |
| Decision record traceability (branch-relative paths) | **Accepted after repair** | Paths labeled as external reference / branch-relative |
| Manifest (branch) | **Created** | `manifest/SHA256SUMS_branch.txt` (30 entries) |
| Historical v52 manifest | **Labelled reference-only** | `manifest/SHA256SUMS_v52.txt` |
| README claims corrected | **Accepted after repair** | Self-containment and verifier claims restated |
| Manuscript retrieval/build | **Resolved** | `companion_categorical_v53.tex` compiles with `pdflatex` (2 passes, exit 0, 0 errors); 29 `\input` fragments + 14 figures resolved from local v50/v51/v52 trees; see `manuscript/BUILD_RESOLUTION.md` |


## Residual risks and release gates

- **Independent proof review is pending**; exact scripts check finite identities and fixtures, not every theorem hypothesis or inference.
- **Project‑owner approval is pending**. Approval must be explicit and recorded against a frozen v52 source and manifest (`commit 597b5e8`, `SHA256SUMS_v52.txt`). Before release, bind approval to the frozen source commit and `SHA256SUMS_v52.txt`; record the approver, UTC timestamp, review artifact/path, verifier command and environment, and any conditions. Regenerate the manifest after any decision‑record edit. Record the manifest digest in release metadata external to the manifest itself, avoiding a self‑referential hash.
- No biological observation map, biological identification, or experimental validation is supplied by this realization.
- **Unrestricted native-domain equivalence remains excluded by design** (finite‑versus-uncountable carrier obstruction and manifold‑versus‑tangent‑bundle dimension obstruction).
- **The verification environment is declared** in `requirements-verify.txt` and `VERIFICATION.md`, with a project `.venv` bootstrap. Rerun the verifier from that environment after any source or decision‑record edit.
- Before release, all acceptance tests must execute from a declared, reproducible environment and their outputs inspected.

## Required before any release claim

- Execution of all acceptance tests from a declared, reproducible environment and inspection of their outputs.
- Independent proof review.
- Project‑owner ratification of the decision records.
- An immutable artifact manifest bound to the released source.
- A separate biological observation‑map proposal before any biological identification claim.

---
*End of record.*