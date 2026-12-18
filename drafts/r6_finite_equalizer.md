# Draft: R6 finite case, `L_cycle ≅ Fix(F)` as an equalizer

Status: **draft for independent review** (not a gate artifact). Written 2026-12-18.
Revised 2026-12-18: finite-set case separated from the metric (continuum) case.

## Setup

Let `F = T_7 ∘ ⋯ ∘ T_1` be the seven-stage composite of the declared binary
realization (`T_i : Z → Z`, `Z = [1/8, 7/8]`, rational maps). The cyclic limit is
`L_cycle = lim (Z ←T_1 Z ←T_2 ⋯ ←T_7 Z ←T_1 ⋯)`, a sequential limit over the
period-7 diagram. Its projection to the first factor is
`P(F) := ⋂_{n≥0} F^n(Z)`.

Two claims are commonly conflated; they have different hypotheses:

- **(A) finite case**: `X` a finite set, `F : X → X` arbitrary.
- **(B) metric case**: `Z` a metric space, `F` a contraction.

## (A) Finite case: `⋂ F^n(X)` = periodic points

**Claim.** For finite `X`, `P(F) = { x : F^k(x) = x for some k ≥ 1 }`.

*Proof.* Since `X` is finite, the chain `X ⊇ F(X) ⊇ F²(X) ⊇ ⋯` stabilizes:
`F^N(X) = F^{N+1}(X) = ⋯ =: Y`, and `F : Y → Y` is surjective, hence bijective
(finite). For `x ∈ P(F) = ⋂ F^n(X)` we have `x ∈ Y`; since `F` is bijective on
`Y`, `x` has an infinite backward orbit, and by finiteness of `Y` that orbit is
eventually periodic; bijectivity makes it periodic, so `x` is periodic.
Conversely a periodic point lies in `F^n(X)` for every `n`. ∎

Hence `Fix(F) ⊆ P(F)`, with equality iff `F|_Y` has no cycles of length ≥ 2
(all length-1). A 2-cycle witnesses the failure: on `X = {a, b}` with
`a ↦ b ↦ a`, `P(F) = X` but `Fix(F) = ∅`.

## (B) Metric case: contraction ⇒ `P(F) = {q*} = Fix(F)`

**Claim.** If `Z` is complete and `F : Z → Z` is a contraction with constant
`λ < 1` in a metric `d`, then `P(F) = {q*}` and `Fix(F) = {q*}`.

*Proof.* Banach: `F` has a unique fixed point `q*` and `F^n(z) → q*` for all `z`.
Then `P(F) = ⋂ F^n(Z) ⊇ {q*}`. Conversely if `z ∈ P(F)` then `z = F^n(z_n)`
for each `n`; but also `d(F^n(w), q*) ≤ λ^n d(w, q*) ≤ λ^n diam(Z)` for every `w`,
so `d(z, q*) ≤ λ^n diam(Z)` for all `n`, forcing `z = q*`. Finally a `k`-cycle
`F^k(x) = x` (`k ≥ 1`) satisfies `d(x, q*) = d(F^k(x), q*) ≤ λ^k d(x, q*)`,
hence `x = q*`; so every cycle is the fixed point. ∎

## Applied to the seven-stage composite

`F` is a contraction on `Z` with constant `≤ 1/8` in the Fisher coordinate
(Theorem `thm:semantic-cycle-v52`), so case (B) applies with `λ ≤ 1/8`:
`L_cycle` projects to `{q*}`, `Fix(F) = {q*}`, and no cycle of length ≥ 2
exists. Note the carrier `Z = [1/8, 7/8]` is a **continuum**, not a finite set;
the finite argument (A) does not apply to it, and the proof above does not use
finiteness of `Z`.

## What this is

- A complete proof of both the finite equalizer statement (A) and the
  contractive metric statement (B), the latter covering the actual carrier.

## What this is not

- The general theorem (arbitrary carrier `D_i`, hidden residuals `P_i`,
  commuting squares `A_i E_{i-1} = E_i T_i`, or the weaker
  `P_i A_i E_{i-1} = T_i`) is not proved here; that is the general R6
  statement pending review.
- No claim that the seven stages are genuine physical processes.

## Reviewer checklist

1. (A): the stabilization `F^N(X) = Y` and bijectivity of `F|_Y` for finite `X`.
2. (B): the `λ^n diam(Z)` step assumes `Z` bounded (true: `Z = [1/8, 7/8]`).
3. Whether `L_cycle` is defined with the `P_i` (hidden residual) or `E_i`
   (embedding) structure; the proof above uses only `F`.
