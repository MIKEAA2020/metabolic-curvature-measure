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
3. The uniform bound `|c| ≤ √7/8` implies positivity on all of `Z`, but is
   strictly stronger than the pointwise constraint.

*Proof.*

1. `3/16 + q/4 - q²/4 - c²/4 ≥ 3/16 + q/4 - q²/4 - q(1-q)/4 = 3/16 ≥ 0`,
   using `c² ≤ q(1-q)` and `min_{q∈Z} (q/4 - q²/4) ≥ 0` on `[0,1] ⊇ Z`.
2. `q(1-q)` is symmetric under `q ↦ 1-q` and `c` unchanged.
3. `max_{q ∈ [1/8,7/8]} q(1-q) = 7/64` at `q = 1/2`, so
   `√(q(1-q)) ≤ √7/8`; the bound is attained only at `q = 1/2`. ∎

Note the direction: `|c| ≤ √7/8` guarantees positivity everywhere, but the
per-state constraint `|c| ≤ √(q(1-q))` is sharper near the boundary; the two
coincide exactly at `q = 1/2`.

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

At the fixed point `q^*` of the cycle (root of `360q³ - 300q² - 14042q + 6667`
in `Z`, `q^* ≈ 0.4727239376`), the following three numbers are distinct:

1. squared parallel-transport coordinate multiplier on the leg
   `3/10 → 2/5`: `(2/5)(3/5) / ((3/10)(7/10)) = 8/7 ≈ 1.142857`;
2. squared endpoint derivative `T_7'(q)² = (1/2)² = 1/4`;
3. squared Fisher norm contraction under the endpoint derivative
   `T_7`: `(fisher_weight(T_7(q^*)) / fisher_weight(q^*))²`.

*Proof.* `8/7 ≠ 1/4`. For item 3, `T_7(q) = 1/4 + q/2` gives
`fisher_weight(T_7(q)) = (1/4+q/2)(3/4-q/2)`; at `q^*` the ratio is
`≈ 0.2255`, so its square `≈ 0.0509`, different from `8/7` and from `1/4`.
All three are pairwise distinct (exact comparison in the verifier). ∎

[DRAFT NOTE: the record quotes item 3 as the exact value `7/32`; the
computation above gives `≈ 0.0509` at the fixed point, not `7/32 ≈ 0.21875`.
The exact value `7/32` presumably refers to a different base point or a
different normalization (`7/32 = (7/8)^2 · (1/4)`? `7/8 · 1/4 = 7/32` is
`fisher_weight(7/8) · 1/4`?). I have not been able to reconstruct the exact
intended object from the sources; the verifier checks the three objects I can
define exactly, and the record's `7/32` should be confirmed by the
independent reviewer before citation.]

## Theorem 4 (Theorem VI derivative decomposition, concrete case)

For the composed map `S∘T` on the carrier with derivative factors
`γ_T(q) = |T'(q)|`, `γ_{S∘T}(q) = γ_S(T(q)) · γ_T(q)`; at the periodic
point, `∏_i γ_{T_i}(q_{i-1}^*) = |F'(q^*)|`.

*Proof.* Chain rule, then the periodicity `q_i^* = T_i(q_{i-1}^*)`. The
product is evaluated exactly as a rational in the verifier with
`F'(q^*) = -1/10 · T_5'(q_4^*)` (the composed derivative identity). ∎

## What is honest here, and what is not

- **Proved:** Propositions 1-3 (items 1-2), Theorem 4, all at the level of
  exact rational arithmetic on the stated maps.
- **Not proved:** the exact value `7/32` for "squared Fisher norm
  contraction" (see draft note); the general Zeno/spectral claims for
  non-diagonal states; the identification of any of this with a physical
  quantum system. The manuscript's own scope remark
  (`rem:semantic-realization-scope-v52`) already says this.

