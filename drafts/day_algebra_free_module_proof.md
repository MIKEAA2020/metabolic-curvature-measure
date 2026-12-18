# Corrected Day Algebra / Free-Module Proof (Draft)

**Source:** Astra independent review S2.2–S2.6; replaces `day_algebra_free_module_proof.md`.

## Conventions (corrected)

- Base category `V`: symmetric monoidal closed, locally finitely presentable.
- Variance convention: **`E = V^{op} × V`** (not `V × V^{op}`). On `E`, the functor
  `A(M,C) = V(C,M)` is a presheaf (contravariant on `E`):
  an arrow `(f,g) : (M,C) → (M',C')` in `E` acts by `u : C → M ↦ f ∘ u ∘ g : C' → M'`.

## Correct Day Convolution

For `Q : E → Set` and `d ∈ E`, the representable `y(d)` satisfies the **correct**
Day formula (review S2.2):

```
(y(d) * Q)(e) ≅ ∫^{b ∈ E} Q(b) × E(e, d ⊗ b)
```

The `Q(e ⊗ d)` reduction in the original draft is false. Counterexample in the
review's finite fixture: `d = (a,a)`, `e = (ε,ε)`, `Q = A` gives
`(y(d)*A)(e) = ∅` while `A(e ⊗ d) = A(a,a) = {*}`. Remove the false lemma.

## Optic Hom-Set (Corrected)

The correct intermediate object replacing `V(C' ⊗ C, M' ⊗ M)` is the
**multiplicity-preserving** coproduct (review S2.2):

```
F_X(Y) ≅ ∫^{R ∈ V} V(M ⊗ R, M') × V(C', C ⊗ R)
```

In the discrete case (V = Set, `⊗` = Cartesian product), this reduces to

```
F_X(Y) ≅ ∐_{R ∈ Set} [M' = M × R] × [C' = C × R]
       ≅ Optic(X, Y)
```

where `X = (M,C)`, `Y = (M',C')`. Distinct residual witnesses `R` remain
distinct — no Boolean collapse.

## Module Direction (Corrected)

The correct module direction is (review S2.5):

```
Optic(X, Y) ≅ Hom_{Mod_A}(F_Y, F_X)
```

An optic residual `R` maps to the module map `R̂ : F_Y → F_X` acting by
`S ↦ R ⊗ S`. The composite `R ⊗ S` of residuals corresponds to composition
of module maps. The reverse direction `F_X → F_Y` does not hold.

## Monoidality

- Multiplication `μ : A * A → A` and unit `η : y(I) → A` are **natural
  transformations** (not isomorphisms). The original Theorem 3's "natural
  isomorphisms" claim is false: `|(A*A)(a,a)| = 2` vs `|A(a,a)| = 1`
  (splittings `(ε,a)`, `(a,ε)`); unit `y(I)(a,a) = ∅` vs `A(a,a) = {*}`.
  Remove the isomorphism claim; keep naturality and associativity/unit laws.
- Strong monoidality `F_X * F_Y ≅ F_{X⊗Y}` is false (implies `A*A ≅ A` for
  `F_I ≅ A`; moving `A` past `y(Y)` requires unavailable structure). Delete.

## Cartesian Mapping-Space Normal Form (Review S12.2)

The independently recoverable normal form:

```
Map(C', C × R) ≃ Map(C', C) × Map(C', R)
```

Pull out the constant factor and apply co-Yoneda. This does not require the
false representable-convolution lemma.

## Status

- Replaces the rejected draft; all false claims removed or corrected.
- Remaining open: general monoidal optic category assembly (conditional).
