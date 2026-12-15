# Independent Proof Review — non-scriptable mathematical theorems (v52)

**Repository:** `github.com/MIKEAA2020/metabolic-curvature-measure`
**Branch:** `arena/9dd14687-metabolic-curvature-measure`
**Scope:** `companion_v52_work` — coherence assembly, Zeno rate, common-frame
descent, radial-gauge bound, all-times viability thresholds, finite RAF
enumeration, inherited v51 input files.
**Method:** machine-checked formalization (Lean 4.15, core only) + exact-rational
re-derivation (Python `fractions`) + line-by-line proof audit against the
manuscript text.
**Status of release gate:** `verify_release_v52.py` **PASSES (exit 0)**; all
`SHA256SUMS_v52.txt` entries verified.

---

## 1. Toolchain

No proof assistant was present in the environment. A Lean 4.15.0 toolchain was
built from source under `.proof-tools/` (untracked):

- Lean 4 sources via GitHub codeload (`leanprover/lean4` tag `v4.15.0`);
- **GMP unavailable** (release-asset hosts blocked) → configured
  `-DUSE_GMP=OFF` (built-in bignum);
- **libuv** built from source (`libuv` v1.48.0) and installed to
  `/usr/local/lib` for runtime linking;
- **cadical** built from source (`arminbiere/cadical` rel-1.9.5) — its
  ExternalProject clone failed during the build and was replaced by a manual
  clone + `src/cadical.mk` build, wired in via `-DCADICAL=…`;
- **stage0 → stage1** completed: `stage1/bin/lean` with the full core
  standard library oleans (`Init`, `Std`, `Lean`, `Lake`);
- **Mathlib is not used** (its olean cache host is blocked): everything below
  is proved against Lean core only, using `decide`, `omega`, `rfl`, and
  probed core lemmas (each lemma name in the files was verified to exist by
  a probe pass before use).

Reproduce with:

```bash
companion_v52_work/proof_review/build_check.sh        # 4 Lean files, exit 0
python3 companion_v52_work/proof_review/check_viability_arithmetic.py   # 29/29
python3 companion_v52_work/verify_release_v52.py      # full release gate
```

---

## 2. Verdict table (per scope item)

| # | Claim family | Machine-checked core | Verdict |
|---|---|---|---|
| 1 | Higher-categorical coherence assembly (∞-coend, Grothendieck construction), `conj:hott-composition`, `thm:higher-cartesian-coend-normal`, `thm:global-feedback-cech-descent`, `thm:canonical-optic-section-action` | `OpticCoherence.lean`: associativity, both unit laws, and the selector-substitution identity of `cor:feedback-coend-selection` — all by `rfl`, zero axioms | **Conjecture / proof obligation as stated by the manuscript.** The Set-level skeleton that *is* claimed proved is machine-checked here; the ∞-coherent assembly is explicitly declared open in `rem:higher-cartesian-coend-scope` and `rem:proof-status-hott`. Wording defects: Findings #2, #4, #5. |
| 2 | Zeno convergence (`thm:zeno-contraction`, `prop:depolarizing-time-scaling`, `thm:feedback-postselection`, `thm:explicit-feedback-zeno`) | `ZenoRate.lean`: contraction core `μ<1 ⟺ pk/2^n>0` (cross-multiplied), all 5 numeric μ configurations with four-decimal displays, scalar fixed-point existence/uniqueness, 2-step iteration identity, `(L+S)/q ≤ 2L/q`, `c_τ<1` criterion, `O(τ)` rate algebra, geometric factor inequality | **Algebraic cores machine-checked.** Analytic inputs (Banach fixed point, Taylor expansions of `e^{-iHτ}`/`F_τ`, discrete Gronwall, positivity/closedness of the uniform limit, `c_{t/N}^N → e^{-λ(1-a)t}`) are standard and correctly cited; audited line-by-line, no defect found. |
| 3 | Common-frame descent with gluing cocycle (`thm:common-frame-multiwall`, `conj:incidence-common-frame`, `whitney_common_frame_v51.tex`) | `CommonFrame.lean`: segment-sum identity `Σ c·ℓᵢ = c·ℓ` (induction), Riemann brackets `(N−1)/(2N) ≤ 1/2 ≤ (N+1)/(2N)`, `ε²` factoring/monotonicity | **Conditional as stated.** The multiwall bound `(M₁A_Σ + ½(M₀L)²e^{M₀Lε₀})ε²` was audited: Dyson tail `e^q−1−q ≤ q²e^q/2` and cone filling `A_Σ ≤ RL/2` are correct standard estimates. Gluing cocycle remains conjectural — no unconditional theorem exists to verify; restricted results are the ones proved. |
| 4 | Radial-gauge conical-star `d_G(H_γ,I) ≤ M r ℓ/2` (quadratic only near apex) | covered by `CommonFrame.lean` (sum identity + brackets); scope statement present at `pedagogical_guide_v52.tex:109`, claim ledger, and the theorem itself | **Sound within declared scope.** The quadratic-near-apex restriction is stated consistently in all four places checked; audit item closed (minor wording nit only). |
| 5 | All-times viability thresholds K≥9 (projection), K≥13 (simpler), K≥5 (final time) | `Viability.lean` (all closed `Nat` facts by `decide`/`omega`, kernel-checked) + `check_viability_arithmetic.py` (29/29 exact-fraction checks) | **All threshold chains re-derived and confirmed**, with **Finding #1**: one intermediate display in the K≥9 chain is false as written (conclusion unaffected). K≥5 and K≥13 chains confirmed unchanged. |
| 6 | Finite RAF enumeration (`prop:raf-finite-witness`, union/finite-witness theorem) | not formalized (finite-set argument, hand-audited) | **Proof correct as written**: every `r ∈ R'` lies in a finite RAF built from a finite derivation; monotonicity of closure, `cl_{R_f}(F) ⊇ F ∪ Z`, and the finite-witness extraction all check out. Formalization possible but not included in the checked set. |
| 7 | Content of 27 inherited v51 input `.tex` files | byte-identity verified by the release pipeline (`verify_release_v52.py`) | **Inherited files are byte-identical** to v51; they are *not* mathematically re-proved here (out of scope per plan). Their internal claims are covered by items 1–6 where applicable. |

Machine-checked totals: **4 Lean files, 0 `sorry`, exit 0**; axiom footprints
are only `propext`/`Quot.sound` (from `rw`), except the four `OpticCoherence`
theorems which are axiom-free (`rfl`).

---

## 3. Detailed findings

### Finding #1 — arithmetic defect in the K≥9 envelope display (conclusion unaffected)

`all_times_viability_bridge.tex` line 179 (and its copies: v51 standalone
line 13666, v52 bridge line 179, v52 standalone line 13982) claims

```
0.7051 * 0.5752849867537252 < 0.4056334432
```

Exact multiplication gives

```
(7051/10000) * (5752849867537252/10^16)
  = 10140836104001290963 / 25000000000000000000
  = 0.40563344416005163852…
```

which **exceeds** `0.4056334432` by ≈ 9.6×10⁻¹⁰. The deposited certificate
`companion_v51_work/H_all_times_viability/reference_biomass_envelope_certificate.json`
records `readout_envelope_upper = 0.4056334441600516`, i.e. the certificate
agrees with the exact product, not with the displayed bound.

- Machine-checked: `Viability.envelope_product_exceeds_manuscript_bound`
  (proved — the display is refuted), plus
  `envelope_product_correct_bound` and `envelope_below_eta` (proved).
- **Impact:** none on the theorem. The remark's conclusion uses
  `c_b·E(9) < η_ref`, and the corrected bound
  `0.4056334441600517 < 0.43048181205` still holds with a wide margin
  (`0.40563344… < 0.41 < 0.43048181205`).
- **Action:** v51 inputs are immutable → v52-side erratum wording only;
  `check_viability_arithmetic.py` now asserts the finding explicitly
  ("FINDING#1: … expected outcome PASS") and the corrected bounds.

### Finding #2 — coherence claims labelled "Conjectures" in three places

Intro lines 391–392, conclusion lines 12628–12629 and 12690–12692 group
`thm:higher-cartesian-coend-normal` and `thm:global-feedback-cech-descent`
under the noun "Conjectures", contradicting their theorem environments and
the correct scoping remarks (`rem:higher-cartesian-coend-scope` ≈ line 9336,
`rem:proof-status-hott` line 9639). **Fix: wording only** (suggest "proved
results and proof obligations" or cite the remark names).

### Finding #3 — release-integrity defects (FIXED this session)

Standalone exports were stale (missing the W2 "Claim layers" section from
`pedagogical_guide_v52.tex:63`) and two manifest lines for the main
`.tex`/`.txt` disagreed with the committed files (the base commit's claim
"All verifier checks pass" was false). Repairs:

- regenerated `companion_categorical_v52_standalone.{tex,txt}` via
  `manuscript/sync_exports_v52.py`;
- updated 5 lines of `SHA256SUMS_v52.txt` (standalone ×2, main tex, main txt,
  verifier);
- `verify_release_v52.py` now **passes end-to-end** (sync ×3, main source,
  bib/guide/red-flags/supplement, 82-entry manifest, semantic/native/
  global-stability scripts, v51 package gate).

### Finding #4 — abstract sentence over-claims (minor)

The abstract's "Set-level coend optic normal and cartesian selected-feedback
construction are proved" is ambiguous relative to
`conj:general-selected-higher-feedback`; it intends
`cor:feedback-coend-selection` / `thm:finite-higher-feedback`. Suggest
naming the two proved results explicitly.

### Finding #5 — `thm:canonical-optic-section-action` closes unconditionally

The statement depends on `Conjecture~\ref{conj:general-selected-higher-feedback}`
but the proof ends with an unconditional "follows by composition of
∞-functors". Suggest prefixing "Assuming the conjecture, …".

### Finding #6 — verifier bootstrap bug (FIXED this session)

`verify_release_v52.py` compared `Path(sys.executable).resolve() != python.resolve()`;
venv `bin/python` symlinks to the base interpreter, so the paths collapsed,
the script never re-exec'd into the pinned environment, and the semantic
checks ran under system Python (missing pinned sympy). Fixed with an
`.absolute()` comparison + comment; manifest line updated.

---

## 4. What was machine-checked, theorem by theorem

### `Viability.lean` (all-times arithmetic)

- displacement composition `S_F + δ₂ = D_F`, `D_R < D_F`;
- K≥9 chain: fraction identity
  `c_b·3D_F/18 = 24915195019/60000000000 < 0.415254 < η_ref`, plus the
  order-R instance;
- K≥13 chain: `3D_F/26 = 10600707/26000000 < 0.40772 < 0.41`;
- margin certificate: `2000·y = 2000·η + 877·den`, `η > 0.43048181205`,
  `y > 0.86898181205`, `x_bio = 21813099/25000000`, cut `877/2000 = 0.43850`,
  `cut ≥ archived`, archived cut ∈ `[0.4384986067, 0.4384986068)` (display
  truncation correct);
- envelope certificate at K≥9: Finding #1 refutation + corrected bounds +
  `E(9) < 3D_F/18 < 0.588929`;
- withdrawn K≥6 claim: `j₆(1/2) − j₆(1) = 1/12 + (2/9)(e^{−3} − e^{−6}) > 0`
  core (`9n + 24(a−c) > 0` from `0 < n`, `c ≤ a`); closed forms for `j₆`
  verified symbolically in the Python script.

### `ZenoRate.lean` (Zeno family)

- `μ < 1` in cross-multiplied form `(Q−P)w < (Q−P)w + Pk` for
  `0 < P ≤ Q`, `0 < k`, `0 < w` — exactly the manuscript's
  `pk/2^n > 0` criterion after cancelling the positive factor `Q`;
- all five numeric configurations: `2/3`, `14/17`, `18/19`, `2/3`, `4/5`
  with four-decimal displays `0.6667 / 0.8235 / 0.9474 / 0.6667 / 0.8000`;
- scalar fixed point of `Ψ(x) = μx + (1−μ)c`: existence and uniqueness
  (`Nat.mul_left_cancel` with `0 < M`);
- two-step iteration identity for `μ = 2/3` (representative of the general
  `Ψⁿ(x) = μⁿx + (1−μⁿ)c` induction, verified symbolically in Python);
- normalisation Lipschitz: `(L+S) ≤ 2L` from `S ≤ L`, criterion instance
  `2·10⁻³ < 5·10⁻³`;
- perturbation rearrangement `d − c·d = e`;
- small-τ criterion: `(1+δ)b < 1−δ` from `b ≤ 1−t`, `2δ < t`, `0 ≤ δ`,
  `t ≤ 1` (this is `c_τ < 1` for `δ = ‖H‖²τ²`, `t = λ(1−a)τ` once the
  `O(τ²)` remainder satisfies `2δ < t`);
- rate algebra: `d·(gτ) ≤ A·τ² ⟹ d·g ≤ A·τ` (the `O(τ)` fixed-point error),
  and the geometric factor `e ≤ 1−g ⟹ eM ≤ M − gM`.

### `CommonFrame.lean` (common-frame / radial-gauge)

- `seg_sum_const`: `Σ c·ℓᵢ = c·ℓ` by induction over the segment list
  (the cone-filling sum step);
- Riemann brackets and positivity of `2N`;
- `ε²` factoring `C₁ε² + C₂ε² = (C₁+C₂)ε²` and monotonicity.

### `OpticCoherence.lean` (Set-level coherence skeleton)

- normal-form composition `eq:optic-normal-composition` well-typed;
- **associativity**, **left unit**, **right unit** — all `rfl`;
- `cor:feedback-coend-selection` substitution identity: composing the two
  selected representatives with
  `σ₂₁(c'') = (σ₁(g₂(σ₂(c''),c'')), σ₂(c''))` equals the normal-form
  composite — `rfl`, zero axioms.

---

## 5. Analytic inputs cited but not machine-checked

Recorded here so the obligations are explicit (all audited in the text and
standard in the literature):

1. completeness of the trace-norm ball (finite dimension);
2. Banach fixed point theorem (contraction `μ < 1`);
3. Taylor expansions: `e^{−iHτ} = I − iHτ + O(τ²)`,
   `F_τ = ρ + τV(ρ) + O(τ²)`;
4. discrete Gronwall for the Euler scheme; positivity/closedness of the
   uniform limit of state-preserving iterates;
5. big-O limit passage `c_{t/N}^N → e^{−λ(1−a)t}`;
6. Dyson tail `e^q − 1 − q ≤ q²e^q/2`; cone filling `A_Σ ≤ RL/2`;
   ODE variation construction of the horizontal lift `H_γ`;
7. fraction-level reduction `μ = (1−p)/((1−p)+pk/2^n)` → scaled `N/D`
   (exact, verified with `fractions.Fraction`).

---

## 6. Deliverables in this directory

| File | Content |
|---|---|
| `Viability.lean` | machine-checked all-times viability arithmetic (incl. Finding #1 refutation) |
| `ZenoRate.lean` | machine-checked Zeno contraction/fixed-point/rate algebra |
| `CommonFrame.lean` | machine-checked segment-sum, Riemann, ε² cores |
| `OpticCoherence.lean` | machine-checked Set-level optic normal-form laws + selector identity |
| `build_check.sh` | runs all four against the local Lean 4.15 toolchain |
| `check_viability_arithmetic.py` | 29/29 exact-rational checks (corroboration) |
| `INDEPENDENT_PROOF_REVIEW.md` | this report |

**Overall verdict:** the non-scriptable theorem families are in sound shape
conditional on their stated conjectures and standard analytic inputs; the
viability arithmetic re-derives correctly with one false intermediate display
(Finding #1, conclusion unaffected); label/scoping wording needs the three
minor fixes (#2, #4, #5); release integrity and verifier bootstrap defects
(#3, #6) were repaired this session and the release gate passes.
