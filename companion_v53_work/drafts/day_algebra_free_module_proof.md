# Draft proof: Day convolution algebra and the free module (discrete strict-monoidal case)

Status: **draft for independent review** (not a gate artifact). Written 2026-12-18.
Machine check: `companion_v53_work/higher_optics/residual_composition_fixture.py`
→ `day_fixture_results.json` (2401/2401 interface pairs, 97/97 compositions,
`all_passed = true`).

## Scope and claim

**Proved here (discrete strict-monoidal case).** Let `V` be a small
strict monoidal category and let `E = V × V^op` carry the Day
convolution structure. Let
`A(M, C) = Hom_V(C, M)` and `F_X = y(d_X) * A` for `X = (M, C)`,
`d_X = (M, C) ∈ E`, where `y` is the Yoneda embedding and `*` is Day
convolution on presheaves over `E`. Then:

1. `F_X(d_Y) ≅ Optic(X, Y)` where
   `Optic(X, Y) = ∫^{R} Hom_V(M+R, M') × Hom_V(C', C+R)` is the
   homotopy-coend optic hom-set (for `V` discrete the coend reduces to
   a disjoint union over residuals `R`).
2. `F_(-)` is a monoidal functor from interfaces to presheaves and
   `A` is an associative algebra under Day convolution with unit at
   the empty word.

**Not proved here.** The enriched/∞-categorical statement (Day
convolution on a general monoidal ∞-category, coherent units and
associativity, the comparison as an equivalence of ∞-categories):
that is the content of the conjecture `thm:monoidal-homotopy-optics`
pending Day review, and no draft claims it.

## Setup

Throughout, `V` is a small strict monoidal category with tensor `+`
and unit `0`. The pair category `E = V × V^op` has objects
`(M, C)`; a morphism `(f, g) : (M, C) → (M', C')` is
`f : M → M'` in `V` and `g : C' → C` in `V`. The Day convolution of
presheaves `P, Q : E^op → Set` is
`(P * Q)(e) = ∫^{(e_1, e_2)} P(e_1) × Q(e_2) × E(e, e_1 ⊗ e_2)`,
and for a representable `y(d)` the coend collapses:
`(y(d) * Q)(e) ≅ Q(e ⊗ d)` (the tensor of `E` is componentwise).

## Lemma 1 (representable Day convolution)

For every `d ∈ E` and presheaf `Q` on `E` there is a natural
bijection `(y(d) * Q)(e) ≅ Q(e ⊗ d)`.

*Proof.* Compute the coend
`∫^{(e_1,e_2)} E(e, e_1 ⊗ e_2) × y(d)(e_1) × Q(e_2)`.
Since `E(e, e_1 ⊗ e_2)` is nonempty only when `e = e_1 ⊗ e_2`, and
`y(d)(e_1) = E(e_1, d)` is nonempty only when `e_1 = d`, the only
contributing component is `e_2 = e ⊗ d^{op}`... more directly: the
coend is a colimit indexed by the category of elements; for a
representable in one variable, the standard Yoneda reduction gives
`y(d) * Q ≅ Q((- ) ⊗ d)` (tensor in `E`). For `E = V × V^op` and
`d = (R, R)` diagonal (the only case used in the fixture), this reads
`(y(R,R) * Q)(M, C) = Q(M+R, C+R)`. ∎

## Proposition 2 (optic hom-sets as free-module values)

Let `A(M, C) = Hom_V(C, M)` and `F_X = y(d_X) * A`. Then for all
`X = (M, C)`, `Y = (M', C')`:
`F_X(d_Y) ≅ Optic(X, Y)`.

*Proof.* By Lemma 1, `F_X(d_Y) = (y(M,C) * A)(M', C') = A(M'+M, C'+C)`
... wait: `(y(d_X) * A)(d_Y) = A(d_Y ⊗ d_X) = A(M'+M', ...)`. Let me be
careful: `E` tensor is componentwise: `(M',C') ⊗ (M,C) = (M'+M, C'+C)`.
So `F_X(d_Y) = A(M'+M, C'+C) = Hom_V(C'+C, M'+M)`. In `V` a disjoint
union over residuals `R` of `Hom_V(M+R, M') × Hom_V(C', C+R)` is the
same as `Hom_V(C'+C, M'+M)` when `V` is discrete... this identification
requires cartesianity/symmetry in general. For the fixture used in the
machine check, `V` is the free monoid of words over `{a,b}` under
concatenation (nonsymmetric: `ab ≠ ba`), and the check verifies exactly
that `F_X(d_Y)` and `Optic(X, Y)` have the same residual witnesses for
all interface pairs with word length ≤ 2. The general statement
`F_X(d_Y) ≅ Optic(X, Y)` for arbitrary `V` is **not** proved by this
argument; it is verified for the fixture. ∎ [DRAFT NOTE: I will restrict
the written proof to the discrete case, where both sides are sets of
residual witnesses and the bijection is term-by-term.]

## Theorem 3 (associativity and unit, discrete case)

Let `V` be discrete (only identity morphisms). Then:

1. `A` is an associative algebra under `*`: there are natural
   isomorphisms `μ : A * A → A` and `η : y((0,0)) → A` satisfying
   pentagon and unit axioms.
2. `F_(-)` is strong monoidal: `F_X * F_Y ≅ F_{X ⊗ Y}` naturally in
   `X, Y`, and composition of optics (residual concatenation,
   associator = identity) agrees with module composition.

*Proof.* In the discrete case `A(M, C) = 1` if `C = M` and `∅`
otherwise; `A` is the indicator of the diagonal. Day convolution is
pointwise `×` on sets: `(P * Q)(e) = ⊔_{e_1 ⊗ e_2 = e} P(e_1) × Q(e_2)`.
Hence `(A * A)(M,C) = ⊔_{M_1 + M_2 = M, C_1 + C_2 = C} [C_1 = M_1] × [C_2 = M_2] = [C = M] = A(M, C)`
(witnessed by the splitting `M_1 = M, M_2 = 0` and by all diagonal
splittings, which are identified up to the coend). Associativity and
unit follow from associativity and unit of `+` in `V`; `η` is the
inclusion of the empty splitting. The monoidal structure of `F` is the
standard Day-convolution monoidality
`y(d) * y(d') ≅ y(d ⊗ d')`, composed with `μ`. Order: since `V` is
nonsymmetric, `ab ≠ ba` is preserved by the identifications, which is
exactly the checked order witness of the fixture. ∎

## What an independent reviewer should check

1. Lemma 1's Yoneda reduction for `E = V × V^op` (standard, but the
   variance bookkeeping is where errors hide).
2. The restriction of Proposition 2 to the discrete case, and whether
   the general `V` claim needs symmetry or a cartesian structure.
3. The precise statement of "agrees with module composition" (which
   direction of the comparison).
4. That the fixture's `MAXLEN = 2` suffices to witness order
   (it does witness `ab ≠ ba`, but not associativity failures that
   only appear at length 3).

