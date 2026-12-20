# Corrected R6 Finite Equalizer (Draft)

**Source:** Astra independent review S7.2–S7.4, S7.6; replaces `r6_finite_equalizer.md`
with separated finite dynamics, bounded contraction theorem, and Fisher
coordinate checks.

## Finite Dynamics (Review S7.2–S7.3)

For arbitrary sets/maps, the left Kan extension `L_{←}(F)` is the eventual
permutation on each cycle; `L_{cyc}(F) ≅ Fix(F)` is a projection/section
bijection (no finiteness or contraction needed).

### Finite sets

For finite `X`, the stabilized persistent image `P(F)` (not `set(X)`) equals
`Per(F)`, the periodic points:

- `P(F) = Per(F)` via endomap enumeration of all 3413 maps on sets of size 1..5:
  `persistent_image(F)` iterates until stabilization; verified `P(F) = Per(F)`.
- `Fix(F) ⊆ P(F)` always; `(P(F) = Fix(F)) ⇔ all points of `P(F)` are fixed`.

Example: `X = {a,b}, F(a)=b, F(b)=a`:
- `P(F) = {a,b}`, `Per(F) = {a,b}`, `Fix(F) = ∅`.
- `Fix(F) ⊆ P(F)` holds strictly.

### Endomap enumeration theorem (review S7.2)

For every endomap `f : X → X` with `|X| ∈ {1,2,3,4,5}`:

- `persistent_image(f) = periodic_points(f)`.
- `fixed_points(f) ⊆ persistent_image(f)`.
- `(persistent_image(f) = fixed_points(f)) ⇔ all points in `persistent_image(f)` are fixed`.

Proof: iterate `current = {0,…,n-1}; nxt = {f[x] : x ∈ current}` until
`nxt = current` (stabilization). The final `current` is `P(F)`. Periodic points
are those returning to themselves after ≤ n iterations. For endomaps, these
coincide.

### Inverse-Diagram Ordering (Review S7.6)

The bonding map in the inverse diagram must be written toward the first
coordinate as `T_1 ∘ ⋯ ∘ T_7`, not `T_7 ∘ ⋯ ∘ T_1`; the maps do not commute:

- `T_2(T_3(q)) = T_2(1/3 + q/2) = 1/4 + 1/6 + q/4 = 5/12 + q/4`
- `T_3(T_2(q)) = T_3(1/4 + q/2) = 1/3 + 1/8 + q/4 = 11/24 + q/4`

These differ by `1/24`, so reversing the order gives a different composite.
This correction is independent of boundedness.

### Weak-Residual Condition Replacement (Review S7.8)

The weak hidden-residual condition `P_i A_i E_{i-1} = T_i` does not compose
(XOR counterexample). Valid replacement requires one of:

- **Strong intertwining**: `A_i E_{i-1} = E_i T_i`, or
- **Global observable compatibility**: `P_i A_i = T_i P_{i-1}`, or
- **Explicit re-embedding**: `E_i P_i A_i`, or
- **Proven invariant residual condition**.

The decision record must state which fixed-point space is identified under
the chosen condition; no weak-residual claim is asserted as a theorem.

## Bounded Metric Theorem (Review S7.4)

### Correct statement

Let `(Z,d)` be a nonempty **bounded, complete** metric space and `F : Z → Z`
a contraction with constant `λ < 1`:

- Then `P(F) = Fix(F) = {q*}` (unique fixed point, iterates converge to `q*`).

### Unbounded negative control (review S7.4)

`Z = ℝ`, `F(x) = x/2`:

- `(Z,d)` is complete and `F` is a contraction with `λ = 1/2`, but
- `Fix(F) = {0}` while `F^n(ℝ) = ℝ` for all `n` ⇒ `P(F) = ℝ ≠ {0}`.
- **Boundedness is a necessary hypothesis**.

### Metric example on `[0,1]`

`Z = [0,1]`, `F(x) = x/2`, `λ = 1/2`:

- `diam(Z) = 1`; `d(F^n(z), 0) ≤ (1/2)^n · 1 → 0`.
- `P(F) = {0} = Fix(F)`.

### Fisher coordinate contraction (review §7.7)

Via `φ(q) = 2 arcsin √q`: `|(φ F φ^{-1})'| < 0.093 √(64/55) < 0.101 < 1/8`.

## R6 Finite Metric Verifier (`drafts/verifiers/verify_r6_finite_metric.py`)

Exact-rational checker; implemented remediation per review S8:

- Finite case: `persistent_image` iterated vs `set(X)`; 3413 endomaps tested;
  `P(F) = Per(F)`, `Fix(F) ⊆ P(F)`, `(P(F) = Fix(F)) ⇔ all fixed on P(F)`.
- Metric case: bounded complete + contraction ⇒ `P(F) = Fix(F) = {q*}`;
  unbounded negative control `ℝ, F(x)=x/2` confirms boundedness hypothesis.
- Fisher norm: fixed-point factor `C(q*) ≈ 0.249442 ∈ (0.2494, 0.2495)`,
  phase-seven factor ≈ `0.247761 ∈ (0.2477, 0.2478)`, both distinct from
  `7/32 ≈ 0.21875`; `≈ 1.0045` note removed and replaced with assertions.
