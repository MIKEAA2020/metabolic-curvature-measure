# Corrected Variance / Coherence Audit (Draft)

**Source:** Astra independent review S5.1–S5.4, S6, S7.7; replaces
`variance_and_coherence_audit.md` with corrected Fisher objects, positivity
proofs, and verified verifier.

## Fisher Objects (Astra Fixture q = 3/10, r = 2/5)

Three pairwise-distinct Fisher quantities (review S5.3):

1. **Squared parallel-transport coordinate multiplier** on leg 3/10 → 2/5:
   `w(2/5)/w(3/10) = (6/25)/(21/100) = 8/7`.
2. **Squared endpoint derivative**: `T_7'(q)^2 = (1/2)^2 = 1/4`.
3. **Squared Fisher-norm factor** at the fixture: `(1/4)·w(3/10)/w(2/5) = (1/4)·(21/100)/(6/25) = 7/32`.

Pairwise distinctness confirmed: `8/7 ≠ 1/4 ≠ 7/32`.

## Fixed-Point Fisher Factor (Correct)

`C(q) = (1/4)·w(q)/w(T_7(q))`, `T_7(q) = 1/4 + q/2`.

`C(q*) ≈ 0.249441596874`, where `q* ≈ 0.4727239376491819` is the unique
fixed point of `F` on `[1/8,7/8]`. `C(q*) ≤ 1/4` and `C(q*) ≠ 7/32`.

The draft's `≈ 1.0045` is none of these: it is `(w(T_7(q*))/w(q*))^2` —
inverted weight ratio, missing derivative factor, squared again. Remove it.

## Phase-Seven Fisher Factor

On the periodic trajectory, `q_6* = 2q* − 1/2`:

`(1/4)·w(q_6*)/w(q*) ≈ 0.2477613873`.

Distinct from both `7/32` and `C(q*)`.

## Signed vs Absolute Separation (Review S5.4)

`F'(q*) ≈ -0.089585768547` (signed derivative) must be stated separately from
the absolute Fisher-norm factors above. `F'(q) = -(1/10)·T_5'(q_4)` exactly,
with `q_4 = 13/24 − q/4`; `sup_Z |F'| ≈ 0.092693498145`.

## Positivity / Coherence (Review S5.1–S5.2)

For `ρ(q,c) = [[1-q, c], [c, q]]`, positivity iff `c² ≤ w(q) = q(1-q)` on `Z =
[1/8,7/8]`.

- `min_Z w = 7/64` (at q = 1/8, 7/8); `max_Z w = 1/4`.
- **Depolarize** `D(q,c) = (1/4+q/2, c/2)`: `det D = w(1/4+q/2) − c²/4 ≥ 55/256 − 7/256 = 3/16`.
- **Swap** `Xρ(q,c)X = ρ(1-q,c)`, `w(1-q) = w(q)`.
- **Complete cycle**: input `c² ≤ 1/4` ⇒ `c²/4 ≤ 1/16 < 7/64 ≤ w(F(q))`
  ⇒ output `det = w(F(q)) − c²/4 ≥ 3/64`. Cycle lift `F_c(q,c) = (F(q), c/2)`
  gives `F_c^n(q,c) = (F^n(q), 2^{-n} c)`; periodicity forces `c = 0`.

## Fisher-Coordinate Contraction (Review S7.7)

Via `φ(q) = 2 arcsin √q`: `|(φ F φ^{-1})'| < 0.093 √(64/55) < 0.101 < 1/8`
— true independently; `Lip(F) ≤ 1/8`.

## Verifier Status (`drafts/verifiers/verify_variance_coherence.py`)

Exact-rational checker; Fisher objects derived (8/7, 1/4, 7/32) not assigned;
swap covariance and coherence grid checked; fixed-point enclosure `b − a = 3/2^72`
with rational-root exclusion; every check is an assert. No unconditional
`True` flags; `7/32` not hardcoded without derivation; pairwise distinctness
enforced with length == 3.
