# Draft audit: variance and coherence (binary diagonal carrier)

Status: **draft for independent review** (not a gate artifact). Written 2026-12-18.
Every symbolic claim below is machine-checkable; see
`companion_v53_work/drafts/verifiers/verify_variance_coherence.py`.

## Objects and conventions

The binary diagonal carrier is `ρ(q) = diag(1-q, q)` on `q ∈ Z = [1/8, 7/8]`
(manuscript `semantic_realization_v52.tex`, §"declared binary realization").
The lifted coherent state is
`ρ(q, c) = [[1-q, c], [c̄, q]]` with real coherence `c`; positivity of `ρ(q,c)`
is equivalent to `c² ≤ q(1-q)`.

Channels on this carrier (record R7/R8):

- **RPSI / depolarizing** `D(q, c) = (1/4 + q/2, c/2)`.
- **Noether / swap** `S(q, c) = (1-q, c)`.
- **Cycle** `F_c(q, c) = (F(q), c/2)` where `F` is the seven-stage cycle of
  `companion_categorical_v52.tex` (Theorem `thm:semantic-cycle-v52`).

## Proposition 1 (positivity/diamond preservation)

If `c² ≤ q(1-q)` and `q ∈ Z`, then:

1. `D` preserves positivity: `(c/2)² ≤ (1/4 + q/2)(3/4 - q/2)`.
2. `S` preserves positivity exactly (it swaps `q` and `1-q` and fixes `c`).
3. The uniform bound `|c| ≤ √7/8` implies positivity on all of `Z`,
   but is conservative in the interior: `min_{q∈Z} q(1-q) = 7/64`
   at the endpoints `q = 1/8, 7/8`, while `max_{q∈Z} q(1-q) = 1/4`
   at `q = 1/2`.

*Proof.*

1. `3/16 + q/4 - q²/4 - c²/4 ≥ 3/16 + q/4 - q²/4 - q(1-q)/4 = 3/16 ≥ 0`,
   using `c² ≤ q(1-q)` and `min_{q∈Z} (q/4 - q²/4) ≥ 0` on `[0,1] ⊇ Z`.
2. `q(1-q)` is symmetric under `q ↦ 1-q` and `c` unchanged.
3. On `Z = [1/8,7/8]`, `q(1-q) ≥ 7/64` (minimum at the endpoints), so
   `c² ≤ 7/64` implies `c² ≤ q(1-q)` throughout. The bound is sharp at
   the endpoints, where `√(q(1-q)) = √7/8`; it is conservative in the
   interior (e.g. `√(q(1-q)) = 1/2` at `q = 1/2`).

## Proposition 2 (coherence attenuation and fixed coherence)

For the seven-stage cycle, `F_c^n(q, c) = (F^n(q), c/2^n)`, hence:

1. Coherence is driven to `0` geometrically: the fixed coherence of any
   periodic orbit is `0`.
2. The full-cycle map preserves the coherence constraint
   `c² ≤ q(1-q)` whenever `F` preserves `q ∈ [0,1]` (true on `Z`) and
   the modular constraint of Proposition 1 holds at each stage.

*Proof.* Iterate `(q, c) ↦ (F(q), c/2)` and use `2^{-n} → 0`; the
constraint at each step is Proposition 1. ∎

## Proposition 3 (three distinct Fisher objects)

Astra §11 identifies three distinct objects on the binary diagonal carrier:

1. **Squared parallel-transport coordinate multiplier** on the leg `3/10 → 2/5`:
   `(2/5)(3/5) / ((3/10)(7/10)) = 8/7 ≈ 1.142857`.

2. **Squared endpoint derivative** `T_7'(q)² = (1/2)² = 1/4`.

3. **Squared Fisher norm contraction under the endpoint derivative** `T_7`:
   `(1/4) · w(q)/w(r)` with `w(q) = q(1-q)` evaluated at the **Astra fixture**
   `q = 3/10`, `r = 2/5`: `(1/4) · (21/100)/(6/25) = 7/32 ≈ 0.21875`.

*Proof.* `8/7 ≠ 1/4`. For item 3, `T_7(q) = 1/4 + q/2` gives
`DT_7 = 1/2`. The Fisher norm ratio at the fixture is
`(1/4) · w(3/10)/w(2/5) = (1/4) · (21/100)/(6/25) = 7/32`.
At the fixed point `q^*` of the seven-stage cycle
(root of `360q³ - 300q² - 14042q + 6667` in `Z`,
`q^* ≈ 0.4727239376`), the same formula evaluates to
`(1/4) · w(q^*)/w(T_7(q^*)) ≈ 1.0045`, different from all three.
The record cites the **Astra fixture value** `7/32`; the fixed-point
value is a separate object. All three are pairwise distinct.
∎

## Theorem 4 (Theorem VI derivative decomposition, concrete case)

For the composed map `S∘T` on the carrier with derivative factors
`γ_T(q) = |T'(q)|`, `γ_{S∘T}(q) = γ_S(T(q)) · γ_T(q)`; at the periodic
point, `∏_i γ_{T_i}(q_{i-1}^*) = |F'(q^*)|`.

*Proof.* Chain rule, then the periodicity `q_i^* = T_i(q_{i-1}^*)`. The
product is evaluated exactly as a rational in the verifier with
`F'(q^*) = -1/10 · T_5'(q_4^*)` (the composed derivative identity). ∎

## What is honest here, and what is not

- **Proved:** Propositions 1-3, Theorem 4, all at the level of exact
  rational arithmetic on the stated maps. The three Fisher objects
  (8/7, 1/4, 7/32) are distinct at the Astra fixture `q=3/10, r=2/5`.
  The fixed-point Fisher norm contraction is a separate object
  (`≈ 1.0045`).
- **Not proved:** the general Zeno/spectral claims for non-diagonal
  states; the identification of any of this with a physical quantum
  system. The manuscript's own scope remark
  (`rem:semantic-realization-scope-v52`) already says this.
