# Corrected Day Algebra / Free-Module Proof (Draft)

**Source:** Astra independent review S2.2–S2.6; replaces `day_algebra_free_module_proof.md`.

## Conventions (corrected)

- Base category `V`: symmetric monoidal closed, locally finitely presentable.
- Variance convention: **`E = V^{op} × V`** (not `V × V^{op}`).
- On `E`, the functor `A(M,C) = V(C,M)` is a presheaf (contravariant on
  `E`). An arrow in `E` satisfies
  `(f,g) : (M,C) → (M',C')` iff `f : M' → M` in `V` and
  `g : C → C'` in `V`. The induced presheaf map is
  `A(f,g) : A(M',C') → A(M,C)`, i.e. `V(C',M') → V(C,M)`,
  given by `u' : C' → M' ↦ f ∘ u' ∘ g : C → M`.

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

Smallness convention: fix a Grothendieck universe `U`; `V` is `U`-small,
so the coend over `R ∈ V` is well-defined as an object of `Set` (or `U`).
Only after writing the variance of each factor
(`M ⊗ R` covariant in `R`; `C ⊗ R` covariant in `R`; `E = V^{op} × V`
contravariant-on-`M`, covariant-on-`C`) is the final optic expression
asserted.

### Discrete word-monoid fixture (separate case; review §2.2)

Let `V` be the **discrete monoidal category of words** under concatenation:
objects are finitely many words, only identity morphisms, tensor is
concatenation. Because `V` is discrete, the coend reduces to a coproduct
over residual words:

```
F_X(Y) ≅ ∐_{R word} [M' = M ⊗ R] × [C' = C ⊗ R]
```

Distinct residual witnesses `R` remain distinct — no Boolean collapse.
This is the case implemented by the finite fixture
(`higher_optics/residual_composition_fixture.py`); it is not `Set`.

### Cartesian `Set` case (separate case; review §2.2)

For `V = Set` with `⊗` = Cartesian product, the coend is *not* a coproduct
over object equalities, since `Set` has nonidentity morphisms. Fix a
Grothendieck universe `U` of small sets; the coend runs over `U`-small
residuals `R`. The mapping-space normal form is derived separately:

```
Set(C', C × R) ≅ Set(C', C) × Set(C', R)
```

Pull out the constant factor `Set(C', C)` and apply co-Yoneda
(`∫^R Set(C', R) × Set(M × R, M') ≅ Set(C' × M, M')`), giving the
cartesian optic normal form with explicit universe assumptions. The
optics hom-set retains full map data `Set(M × R, M') × Set(C', C × R)`
followed by coend quotienting; the equality brackets of the discrete
case are invalid here.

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
