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
> `Z = [1/8, 7/8]` as a **binary-state scalar realization** of the selected
> semantic-cycle interfaces, with the contract amendments below. Approval
> would authorize only that scoped construction and its stated exact
> identities. It would not certify the full manuscript for release,
> extend the construction to unrestricted native domains, or establish a
> biological or experimental realization.

> **Definitions**:
> - *"Binary-state scalar realization on Z"* means a construction with a
> **finite alphabet `{0,1}`** and a continuum parameter `q ∈ Z = [1/8, 7/8]`
> whose maps, metrics, and invariants are defined on `Z` and evaluated at
> finitely many points (or exact symbolic intervals). It does **not** claim
> unrestricted native-domain equivalence. The word "finite" applies to the
> alphabet, outcomes, interfaces, and fixtures — not to the interval `Z`
> itself.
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
| **DR-01** | Probability laws over two certified RAF closure alternatives | RAF with reactions `r1: f→a` (substrates `{f}`, catalysts `{f}`, products `{a}`) and `r2: a→b` (substrates `{a}`, catalysts `{a}`, products `{b}`) and `r3: b→c` (substrates `{b}`, catalysts `{c}`, products `{c}`). Two closure operators: **`C_RAF(S)`** (structural food closure — products added when substrates available; catalyst tested afterward as a separate condition) and **`C_start(S)`** (constructively catalyzed reachability — both substrate and catalyst must be available to fire). `C_start({r1,r2,r3}) = {f,a,b}` while `C_RAF({r1,r2,r3}) = {f,a,b,c}`, giving strict inclusion `C_start ⊊ C_RAF` on the `{f,a,b,c}` fixture. `c` IS produced by `r3` under `C_RAF` (r3's products include `c`) — the claim "`c` is never produced" is false under structural closure. Pruning outside certified support (r3 under C_start) tested via `verify_native_interfaces.py` (`raf_checks`). With catalytic seed supplied independently with probability `s`, the induced availability model is `T_seed(q) = s·q` — a genuine decision requiring interval-invariance, not hidden by clipping outputs. Per-claim status: `C_start ⊊ C_RAF` proved on fixture; `T_seed` decision pending ratification. |
| **DR-02** | Binary diagonal depolarizing quantum channel | Quantum channel `K2 = [[3/4, 1/4], [1/4, 3/4]]` acting on diagonal density matrices `ρ = diag(p, 1−p)` with input law `p = law(q) = (1−q, q)`. The affine map `T2(q) = 1/4 + q/2` satisfies `marginal(K2, law(q)) = law(T2(q))`. The full density-operator space and unrestricted quantum dynamics are outside scope. The binary-state encoding is `{0,1}`; `q ∈ [1/8, 7/8]` is the admissible range. |
| **DR-03** | Affine binary IFS with branch probabilities `1/3, 2/3` | Two affine branch maps: <br>— Branch 0: output `z = q/2`, probability `(1−q)(1/3)` <br>— Branch 1: output `z = (1+q)/2`, probability `q(1/3) + (1−q)(2/3)` <br>Mean semiconjugacy: `E[z] = 1/3(q/2) + 2/3((1+q)/2) = 1/3 + q/2 = t3(q)`. Branch-channel realization matrix `K3 = [[2/3, 1/6], [1/3, 5/6]]`. The shared observable is the mean `E[z]`. Test points at rational `q ∈ {1/8, 1/4, 1/2, 3/4, 7/8}`.<br><br>**Incorporated R2 items**:<br>• **R2 (generative coupling)**: X ~ Bernoulli(q), B ~ Bernoulli(2/3) independent, Z' = (X+B)/2, Y|X,B ~ Bernoulli(Z') reproduces K3 exactly: conditional output laws are K3 columns and marginal under X~law(q) gives law(t3(q)).<br>• **R2b (all-measures semiconjugacy)**: `R_# M μ = K3 R_# μ` for every measure μ on {0,1}: output law Y of the generative coupling satisfies law(Y) = K3 μ, verified for μ = δ_0, δ_1, and μ = law(q).<br>• **R2c (stationary variance obstruction)**: Stationary IFS measure π = law(2/3) = (1/3, 2/3) is K3-invariant with mean m* = 2/3; audit records stationary variance v* = 2/27. A measure concentrated at 2/3 (delta) has variance 0 ≠ 2/27. Binary mean-only observation cannot distinguish them. The semiconjugacy theorem remains pending full proof review; the R2 items are checked finite-verify deliverables.
| **DR-04** | Continuous unitary swap symmetry | One-parameter unitary family `U(t) = cos(t)·I − i·sin(t)·X` with `X = [[0,1],[1,0]]`. At `t = π/2`: `U(π/2) = −iX`, and `U(π/2)·ρ·U(π/2)†` swaps the diagonal entries: `diag(q, 1−q) → diag(1−q, q)`. The declared swap observable action is `T4(q) = 1−q`. Conserved algebra: `aI + bX` is preserved under conjugation by `U(t)` for all `t`. It is **not** a claim of equivalence between full quantum and RAF carriers. |
| **DR-05** | Uniform-source binary BA with log-2 Hamming distortion | BA update `T5(q) = (q/(2−q) + 2q/(1+q)) / 2`. The binary-source transition `ba_channel(q)` has rows `(1−p1_x0, 1−p1_x1)` and `(p1_x0, p1_x1)` with `p1_x0 = q/(2−q)`, `p1_x1 = 2q/(1+q)`. Then `marginal(ba_channel(q), (1/2, 1/2)) = law(T5(q))`. Derivative `T5'(q) = 1/(q+1)² + 1/(2−q)²`. The derivative's maximum over the closure of the binary domain `{q ∈ [0,1]}` is `5/4` (attained at `q=0` and `q=1`); over the realized interval `[1/8, 7/8]` the maximum is `≈1.0745` at the interval endpoints `q=1/8, 7/8`. The claimed derivative bound `5/4` refers to the algebraic maximum on `{0,1}`; the bound applies to the realized interval with the stated endpoint values. No general BA identification is asserted. |
| **DR-06** | Synchronized channel-compatible WCIG | Synchronized WCIG with channel `K6 = [[9/10, 1/10], [1/10, 9/10]]`, transport map `T6(q) = 1/10 + 4q/5`. Gibbs update equality: `gibbs_weights(q, weights=r/p)` where `r = marginal(K6, law(q))` and `weights[i] = r[i]/p[i]` yields update `= r = law(T6(q))`. Synchronization condition: the incoming prior `q0` must equal the state `q`; Bayes inverse exists when `q0 = state`. The posterior function returns `B = posterior(p, K6, r)` with `B[x][y] = joint[y][x]/r[y]`. <br>Error cases (checked in `verify_semantic_cycle.py` and `verify_native_interfaces.py`): <br>— `ERROR_NORMALIZATION`: `marginal(K6, p) ≠ qplus`. <br>— `ERROR_DESYNC`: `q0 ≠ state`. <br>— `ERROR_ZERO_OUTPUT`: `qplus[y] = 0` but `joint[y] > 0`. <br>— `ERROR_TYPE`: invalid prior, channel, or output shape. It does **not** establish data-driven channel discovery. |
| **DR-07** | Binary Fisher–Rao unit-frame section with geodesic transport | Unit-frame section `σ(q) = (q, √(q(1−q)))` on `Z = [1/8, 7/8]`. Fisher weight `fisher_weight(q) = q(1−q)`. Squared transport multiplier `transport_squared(q, r) = fisher_weight(r) / fisher_weight(q)`. The transport is an isometry: `transport_squared(q, r)·fisher_weight(q) = fisher_weight(r)`. Composition telescopes: `transport_squared(q, r)·transport_squared(r, s) = transport_squared(q, s)`. Inversion: `transport_squared(q, r)·transport_squared(r, q) = 1`. Unit-frame isometry: `transport_squared(q, r)·fisher_weight(q) = fisher_weight(r)`. <br>**Fixture** (verified in `verify_semantic_cycle.py`, run output): <br>— Input `q = 1/4`. <br>— WCIG output `r = marginal(K6, law(1/4)) = 3/10` (i.e., `law(t6(1/4))`). <br>— Fisher endpoint `s = t7(r) = 1/4 + r/2 = 2/5`. <br>— Transport squared `transport_squared(r, s) = 8/7`. <br>— Fixed-point enclosure from `cycle(q)=q`: unique root of `360q³−300q²−14042q+6667=0` in `Z`; enclosure `[558093919701164160581/1180591620717411303424, 2232375678804656642327/4722366482869645213696]` (width `3/4722366482869645213696`). <br>It does **not** identify a full statistical tangent bundle. |

## Alternatives paragraph

The alternative of identifying all native domains is **not adopted**. The source gives two precise obstruction results:

- **Finite-alphabet-versus-uncountable carrier obstruction**: the proposed realization operates on the binary alphabet `{0,1}` with continuum parameter `q ∈ Z = [1/8, 7/8]`; identifying it with an uncountable carrier (e.g., the full tangent bundle or a continuous quantum state space) is ruled out by cardinality.
- **Manifold-versus-tangent-bundle dimension obstruction**: the Fisher section `σ(q)` is a unit‑frame section on `Z`; the full tangent bundle has fibre dimension 1 everywhere and cannot be identified with a single‑parameter section restricted to `Z`.

The decision is to make a realization on explicit subcarriers (`Z = [1/8, 7/8]` with alphabet `{0,1}`), not to claim those obstructions disappear.

## Contract amendments

The following contract amendments are proposed to the v52 source. Each amendment replaces any demand for full native-domain identification with a scoped, defined alternative.

1. **Realized-subcarrier isomorphisms over a common observable** — Objects are the carrier structures (probability laws, channel outputs, IFS means, swap observables, BA updates, WCIG marginals, Fisher sections) **restricted to the common observable** `Z = [1/8, 7/8]`. An isomorphism between two such realized subcarriers is an **exact rational bijection** preserving the observable structure (`law(q)` → `law(q')`). No demand for full native-domain identification is made.

2. **Isomorphism acceptance criteria per interface** — For each interface, explicitly name: the realized carrier `C_i`, the observable `o_i : C_i → Z`, the section `s_i : Z → C_i`, and the equation `o_i ∘ s_i = id_Z`. State which additional structure each interface promises to preserve (dynamics / metric / probabilistic). Mean semiconjugacy alone (DR-03) is **not** an isomorphism unless the observable isomorphism equation is proven.

3. **The Fisher carrier is an explicit unit-frame section, not the full tangent bundle** — The Fisher carrier is the section `σ(q) = (q, √(q(1−q)))` on `Z = [1/8, 7/8]` with `fisher_weight(q) = q(1−q)`. This is **not** the full tangent bundle (which has a 1‑dimensional fibre at every point of the ambient parameter space).

4. **Error semantics** — An "error" is a tagged failure value (`ERROR_NORMALIZATION`, `ERROR_DESYNC`, `ERROR_ZERO_OUTPUT`, `ERROR_TYPE`), **not** a numerical deviation. Composition rule: `cycle()` uses `assert` statements at each stage boundary, so the first stage that fails aborts with `AssertionError`; error tags are returned only by `posterior()` on invalid input. A cross-interface failure test links an `ERROR_ZERO_OUTPUT` from `posterior()` on the WCIG stage to the subsequent `test_composite()` call aborting. Composition law for additive/multiplicative error bounds is **not** asserted; only binary pass/fail termination is defined.

5. **Residual priors are synchronized with the actual incoming law** — Synchronization is the condition `q0 = state` (the incoming prior’s state value must equal the system state). Under this condition, the Gibbs update equals the channel output: `gibbs_weights(q, weights=r/p) = law(T6(q))` where `r = marginal(K6, law(q))`. If the incoming law is not in the allowed family `{law(q) : q ∈ Z}`, the synchronization contract excludes it; the construction does **not** show that WCIG discovers an unknown channel.

6. **Typed examples** — A *backward posterior witness* is the tuple `(p, qplus, B)` returned by `posterior(p, K, qplus)` where `p` is the incoming prior law, `qplus` is the posterior mean, and `B` is the posterior transition matrix (inputs: prior `p`, channel `K`, output mean `qplus`; outputs: witness tuple `(p, qplus, B)`). An *observable pullback* is the equality `pairing(r, h) = pairing(p, pullback(K, h))` for `h` in the observable space (inputs: output `r`, observable `h`, channel `K`, prior `p`; outputs: scalar pairing value). The two are **typed differently** and operate in opposite directions.

7. **Artifact path base** — All artifact paths are declared relative to one declared path base (`companion_v52_work/` as the script-relative base, and repository root as the manifest base). The pinned SymPy version (`sympy==1.14.0` in `requirements-verify.txt`) is distinguished from the full recorded environment (project `.venv` with `python3`, `numpy`, `scipy`, `mpmath` versions as declared in `VERIFICATION.md`).

8. **Synthetic kinetic example role** — The synthetic kinetic example (`C_kinetic_realization/verify_global_stability.py`) is **contextual evidence outside DR-01..DR-07**; it is not required acceptance evidence for any DR and does not certify biological kinetics or experimental validation.

- **Composite Lipschitz bound: `1/8`** — The cycle map `cycle(q) = t7∘t6∘t5∘t4∘t3∘t2∘t1(q)` on `Z = [1/8, 7/8]` satisfies `|cycle(q1)−cycle(q2)| ≤ (1/8)|q1−q2|` for all `q1,q2 ∈ Z`. The per-stage Lipschitz constants are `LIPSCHITZ = (1, 1/2, 1/2, 1, 5/4, 4/5, 1/2)` (product = `1/8`). Each constant is a proven bound: `t1` slope 1 (identity), `t2` slope `1/2`, `t3` slope `1/2`, `t4` slope `1` (reflection), `t5` derivative `≤ 5/4` on `{0,1}` and `≤ 1.0745` on `[1/8,7/8]`, `t6` slope `4/5`, `t7` slope `1/2`.

- **Unique fixed point with exact rational enclosure** — The cycle map `F(q) = cycle(q)` has exactly one fixed point in `Z`, enclosing the unique real root of `360q³−300q²−14042q+6667=0` in `Z`. The enclosure is `[lo, hi]` where `lo = 558093919701164160581/1180591620717411303424`, `hi = 2232375678804656642327/4722366482869645213696`, and `hi−lo = 3/4722366482869645213696`. The enclosure is certified by bisection (70 iterations, proved via sign changes `F(a)−a ≥ 0`, `F(b)−b ≤ 0`). This is a **computationally exact enclosure** (verified in `verify_semantic_cycle_checks.py`).

- **Perturbation bound** — Two distinct results, explicitly separated:

  **(a) Coarse product bound (conservative):** For the perturbed map `F̃(q) = cycle(q) + δ` with `δ = 1/1000`, the distance between any fixed point `q̃` of `F̃` and the true fixed point `q*` of `cycle` satisfies `|q̃ − q*| ≤ (8/7)·δ = 1/875`. This follows from the contraction modulus `1/8` of `cycle` on `Z` and the unit-frame Fisher geometry; the product `1/(1−1/8) = 8/7` is a conservative coarse bound.

  **(b) Sharp attenuation result:** Certified in `verify_semantic_cycle_checks.py` with `δ = Q(1,1000)`: `|q̃ − q*| ≤ (45/49)·δ ≈ 0.918δ`. The interval `F'(q*) ∈ [−0.0927, −0.0889]` → `|q̃ − q*| ≤ δ/(1+4/45) = 45δ/49`. This is **attenuation**, not amplification.

  - The fixture ratio `(6/25)/(21/100) = 8/7` is a **coincidence**; state this explicitly. The residual estimate `|x−x*| ≤ (8/7)·|x−F(x)|` is distinct from the Fisher coordinate ratio and from the perturbation bound.

- **Exact `T5'` range** — `T5'(q) = 1/(q+1)² + 1/(2−q)²`; exact maximum over `[1/8,7/8]` at interval endpoints `≈ 1.0745`; over `{0,1}` the algebraic maximum is `5/4`. The bound `5/4` refers to the `{0,1}` values; the realized interval uses `≈1.0745`.

- **Sharp product bound separation** — Three distinct results:
  1. Product-of-constants coarse bound `1/(1−1/8) = 8/7` (conservative).
  2. Sharp residual estimate `|x−x*| ≤ (45/49)·δ ≈ 0.918δ` (attenuation).
  3. Fisher coordinate ratio (e.g., `(6/25)/(21/100) = 8/7` as a coincidence, not a general theorem).
  These are not interchangeable; each applies to a different geometric or analytic aspect.

- **Exact nonidentity WCIG–Fisher fixture `1/4 → 3/10 → 2/5` with transport multiplier squared `8/7`** — Starting from input `q = 1/4`: (i) WCIG stage with channel `K6` and uniform source yields output `r = marginal(K6, law(1/4)) = 3/10` (i.e., `law(t6(1/4))`). (ii) Applying the shift `t7(r) = 1/4 + r/2` gives `s = 2/5`. (iii) The squared transport multiplier on this segment is `transport_squared(r, s) = 8/7` (ratio `fisher_weight(2/5)/fisher_weight(3/10) = (6/25)/(21/100) = 24/21 = 8/7`). This fixture is a **verified finite check**, not a full-domain theorem.

## Phase 2 structural strengthening targets

The following items from the four-source joint evaluation have been incorporated into this record where they extend the scoped binary realization; the remainder are deferred to v53 incidence/wavelet work.

| Target | Description | Source | Status |
|---|---|---|---|
| **R6. Phase-indexed cyclic realization** (Astra Theorem I) | Cycle `Z_0 → T_1 Z_1 → T_2 … → T_7 Z_0`; carriers `D_i`; commuting squares `A_i E_{i-1} = E_i T_i` (or weaker `P_i A_i E_{i-1} = T_i` with hidden residuals); compose `F = T_7 ∘ ⋯ ∘ T_1`, `𝒜 = A_7 ∘ ⋯ ∘ A_1`, `𝒜 E_0 = E_0 F`; cyclic limit `L_cycle ≅ Fix(F)`. | Astra 6.3 §1 | Incorporated as forward item; v53 proof review pending |
| **R7. DR-02 quantum coherence** | Characterize discarded coherence on diagonal carrier `ρ(q) = diag(1−q,q)`: `tr(ρX) = 0`. Conserved-coherence extension: lifted state `ρ(q,c)` with real coherence `c`, `c² ≤ q(1−q)`; swap endpoint `(q,c) ↦ (1−q,c)`; positivity guaranteed throughout `Z` when `|c| ≤ √7/8`. | Astra 6.3 §6.2 | Incorporated; extension connects depolarization `(q,c) ↦ (1/4+q/2,c/2)` vs Noether preservation of `c` |
| **R8. DR-04 Noether non-degeneracy** | Separate three claims: (1) ambient continuous unitary evolution `U(t)`, (2) endpoint action `T_4(q) = 1−q` on diagonal states, (3) specific observables conserved throughout. Conserved-coherence extension: depolarizing `(q,c) ↦ (1/4+q/2,c/2)` attenuates `c` while Noether preserves `c`; full cycle `(q,c) ↦ (F(q),c/2)` has fixed coherence `0`. | Astra 6.2, Astra 6.3, Sonnet | Incorporated |
| **R9. DR-05 sequential BA channel** | Channel `K5(q)` with `K5(1/2) = [[5/6,1/6],[1/6,5/6]]` vs `W_{1/2} = [[2/3,1/3],[1/3,2/3]]` — same output marginal, different conditional semantics. Two backward witnesses: `B^source_q(x|y)` (which fresh source likely generated output) vs `B^proposal_q(z|y)` (which incoming proposal likely preceded output). | Astra 6.3 §7.2, §7.3 | Incorporated |
| **R10. DR-06 fixed-channel representability** | Score field `d(q) = log((1+8q)(1−q)/(q(9−8q)))`; negative control `d_ε = d + εq(1−q)` must be rejected; state-dependent scores necessary for nonidentity mixing. Fixed score insufficient: if `d(q) ≡ d_0` then `G''(q) ≠ 0` except `d_0 = 0` (identity channel). | Astra 6.3 §8.2, §8.3 | Incorporated |
| **R11. DR-07 three Fisher objects + Theorem VI** | Three distinct objects: (i) squared parallel-transport coordinate multiplier `8/7` (leg `3/10 → 2/5`), (ii) squared endpoint derivative `1/4`, (iii) squared Fisher norm contraction `7/32`. Theorem VI derivative decomposition: `γ_{S∘T} = γ_S(T)·γ_T`; at periodic point `∏γ_{T_i}(q_{i-1}^*) = F'(q*)`. | Astra 6.2 + §11 | Incorporated |
| **R12. Complete path-law system** | Joint law `P_q(x_0,…,x_7) = p_0(x_0)∏ K_i(q_{i-1})(x_i|x_{i-1})`; every marginal `X_i ~ π(q_i)`; composed backward decoder `B_cycle = B_1…B_7`; invariant periodic law `ν(i,x) = (1/7)π_x(q_i^*)`. Population vs individual transmission separation: `T_5'(1/2)−λ_5(1/2) = 2/9`; `F'(q) = −1/10 T_5'(q_4)` vs individual trajectory `λ(K_cycle(q)) = −1/10 λ_5(q_4)` — need not agree. | Astra 6.3 §9, §10 | Incorporated |

## Verification traceability (not ratification)

The following checks are recorded as passing in the repository artifacts (commit `597b5e8`, environment: project `.venv` with `sympy==1.14.0`, run via `python3 companion_v52_work/verify_release_v52.py`). They establish only the listed finite checks; they do **not** certify the mathematical arguments or approve the record.

| Scope | Check/artifact | What it checks | Evidence type | Limit |
|---|---|---|---|---|
| Cross‑cutting package | `companion_v52_work/verify_release_v52.py` and `SHA256SUMS_v52.txt` | Synchronized exports, source/input identity, manifest paths and hashes, v51 preservation, included verification scripts | Cross-package manifest | Does not certify the mathematical arguments or approve the record. |
| DR‑01 | `semantic_realization/verify_native_interfaces.py` (`raf_checks`) | `C_start ⊆ C_RAF` strict inclusion on `{f,a,b,c}`; `C_RAF({r1,r2,r3})` reaches `c`; negative reaction `r4` (catalyst absent) never fires; `T_seed(q)=sq` scaling | Exact fixture (reaction-set closure) | Checks the supplied finite RAF fixture, not all RAF systems. |
| DR‑02 | `verify_semantic_cycle.py`; `verify_semantic_cycle_checks.py` | Binary channel identities; exact Kraus completeness for `K2` only | Exact fixture (symbolic identity) | Does not identify unrestricted quantum states. |
| DR‑03 | `verify_native_interfaces.py` (`ifs_checks`) | Mean semiconjugacy and branch‑channel identities at rational test points `q ∈ {1/8, 1/4, 1/2, 3/4, 7/8}` | Sample evaluation (finite check points) | The theorem and complete contract still require proof review; finite samples alone are not a proof. |
| DR‑04 | `verify_native_interfaces.py` (`noether_checks`) | The binary swap `T4(q)=1−q` and conserved algebra `aI+bX` | Exact fixture (symbolic identity) | Applies to the stated two‑dimensional fixture `q=π/2`. |
| DR‑05 | `verify_native_interfaces.py` (`ba_derivative_checks`) | The displayed derivative `T5'(q) = 1/(q+1)² + 1/(2−q)²` and endpoint values `5/4` at `q=0,1`; max over `[1/8,7/8]` at interval endpoints `≈1.0745` | Exact fixture (symbolic identity) | Applies to the declared binary BA update; endpoint max refers to `{0,1}` algebraic values. |
| DR‑06 | `verify_semantic_cycle.py` | Synchronized WCIG output, posterior identities, and error cases (`ERROR_NORMALIZATION`, `ERROR_DESYNC`, `ERROR_ZERO_OUTPUT`, `ERROR_TYPE`) | Exact fixture (symbolic identity) | Does not establish data-driven channel discovery. |
| DR‑07 | `verify_semantic_cycle.py` and `verify_semantic_cycle_checks.py` | Fisher transport identities, fixture `1/4→3/10→2/5` with transport squared `8/7` | Sample evaluation (fixture) | Does not identify a full statistical tangent bundle. |
| R13 | `verify_incidence_cocycle.py` | Gauge convention `H_j = g_ij⁻¹H_i` validated on depth-2 path graph; wrong convention `H_j = H_i·g_ij⁻¹` agrees at depth 1 but gives wrong frame at depth 2 | Exact fixture (integer SO(3)) | Applies to the incidence/cocycle descent fixture, not unrestricted gauges. |
| Composite cycle | `verify_semantic_cycle.py`, `verify_semantic_cycle_checks.py` | Unique fixed point enclosure `[lo,hi]` (root of `360q³−300q²−14042q+6667=0`); perturbation bound `|q̃−q*| ≤ (8/7)·δ` (coarse, conservative) | Exact fixture (symbolic identity) | The fixed-point enclosure is a computationally exact enclosure; the perturbation bound is the coarse product bound, not the sharp attenuation result. |
| Synthetic kinetic example | `C_kinetic_realization/verify_global_stability.py` | Symbolic Lyapunov and cyclic identities for the stated synthetic system | Symbolic identity (analytic proof reference) | Separate from biological kinetics, experimental validation, and all‑times viability. |

Verification dependencies are pinned in `companion_v52_work/requirements-verify.txt` (`sympy==1.14.0`). The `verify_release_v52.sh` wrapper, or a direct `python3 companion_v52_work/verify_release_v52.py` invocation, creates or reuses the project `.venv` and runs the verifier there; no manual `PYTHONPATH` is required. The repository's `V52_INTEGRATION_AUDIT.md` records the verification run and the earlier PDFLaTeX/BibTeX build.

**Manifest**: `SHA256SUMS_v52.txt` contains 90 entries pinned to the current commit `597b5e8`. Each manifest entry's SHA‑256 is verified against the file at the path relative to repository root. The manifest digest is recorded in release metadata external to the manifest itself, avoiding a self‑referential hash.

## Residual risks and release gates

- **Independent proof review is pending**; exact scripts check finite identities and fixtures, not every theorem hypothesis or inference.
- **Project‑owner approval is pending**. Approval must be explicit and recorded against a frozen v52 source and manifest (`commit 597b5e8`, `SHA256SUMS_v52.txt`). Before release, bind approval to the frozen source commit and `SHA256SUMS_v52.txt`; record the approver, UTC timestamp, review artifact/path, verifier command and environment, and any conditions. Regenerate the manifest after any decision‑record edit. Record the manifest digest in release metadata external to the manifest itself, avoiding a self‑referential hash.
- No biological observation map, biological identification, or experimental validation is supplied by this realization.
- **Unrestricted native-domain equivalence remains excluded by design** (finite‑versus-uncountable carrier obstruction and manifold‑versus‑tangent‑bundle dimension obstruction).
- **The verification environment is declared** in `requirements-verify.txt` and `VERIFICATION.md`, with a project `.venv` bootstrap. Rerun the verifier from that environment after any source or decision‑record edit.
- Before release, all acceptance tests must execute from a declared, reproducible environment and their outputs inspected.

## Phase 3 v53 manuscript gates (do not approve v53 until resolved)

| Target | Description | Source | Status |
|---|---|---|---|
| **R13. Gauge convention fix** | (iii) `g_ij = h_i⁻¹h_j` vs (iv) `ẽ_i = e_i h_i` — (iv) fails as printed, holds with `h_i⁻¹`. Descent theorem uses opposite convention; Remark propagation `H_j = H_i g_ij⁻¹` with `D_ij = H_i⁻¹g_ij H_j` gives non-identity defect on depth-2 path; verifier's `H_j = g_ij⁻¹H_i` correct; fixtures complete graphs on 3 vertices (depth 1) so error invisible. Fixed by adding depth-2 path-graph fixture to `verify_incidence_cocycle.py`: correct convention `H_j = g_ij⁻¹H_i` consistent; wrong convention `H_j = H_i·g_ij⁻¹` agrees at depth 1 but gives wrong frame at depth 2 (certificate: `certificates/nonabelian_positive_fixture.json`, key `depth2_gauge_convention`). | Sonnet | Resolved |
| **R14. Missing gate artifacts** | `proof_status/`, `day_algebra_free_module_proof.md`, `variance_and_coherence_audit.md` absent; checkpoint box still reads "v52 working revision"; v53 cannot build in place (ten `\input`s + figures in v52 folder). | Astra 6.3 + Sonnet | Gate condition |
| **R15. Promotion gating** | Monoidal-optics theorem "proposed, pending independent Day review" but v53 abstract claims it constructed — keep "proposed" until review artifact exists. | Sonnet | Gate condition |

## Phase 4 approval criteria / exit conditions

Approval is bound to one frozen commit containing manuscript + certificates + verifiers; record manifest digest externally (avoid self-referential hash); record approval in a separate attestation referencing both frozen record and manifest (edits invalidate attestation for changed version). Separate mathematical release gates from gates for a future biological observation-map claim.

Exit conditions:
- All six verification scripts pass from a clean checkout (no absolute paths).
- Exhaustive finite check: Sonnet verified 13,824 triangle assignments over rotation group (0 mismatches, 0.2s) — extend to depth ≥2 graphs and vertex-gauge orbits.
- Non-abelian radial-gauge fixture (current one is abelian `so(2)`, commutator never exercised).
- Independent symbolic derivation for all rational maps (replace grid checks); `count_roots` + monotonicity for fixed point.
- **Freeze then attest** (R20): freeze proposed record + manifest first; record project-owner approval in a separate attestation (`companion_v52_work/V52_ATTESTATION.json`) referencing both the frozen commit and the manifest digest (edits invalidate attestation for changed version). Attestation at v52 references commit `597b5e8` and manifest digest `c9397b9f6d9a7960bf1c200e9e0a4fe336f2a4f8d9ba52983aa67468c8b24b10`.
- **Separate release gates** (R21): mathematical release gates vs gates for a future biological observation-map claim (proposing an observation map ≠ supplying validating evidence).
- **Approval bound to one frozen commit** (R22): record manifest digest externally; avoid self-referential hash; approval recorded against frozen commit.

Gate artifacts: the attestation (`V52_ATTESTATION.json`) is a separate file from the decision record, edited only on ratification. Until project-owner approval is recorded, `approver` and `approval_date_utc` remain `null` and status stays `PROPOSED_FOR_APPROVAL`.

## Required before any release claim

- Execution of all acceptance tests from a declared, reproducible environment and inspection of their outputs.
- Independent proof review.
- Project‑owner ratification of the decision records.
- An immutable artifact manifest bound to the released source.
- A separate biological observation‑map proposal before any biological identification claim.

---
*End of record.*