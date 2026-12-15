import Init

/-!
# Independent formal check: Set-level optic normal form (v52)

Toolchain: Lean 4.15 (core only, no mathlib).

Source: `thm:optic-set-normal-form` and `cor:feedback-coend-selection`
(main text `companion_categorical_v52.tex`, section
`sec:coend-optics`).

The theorem states that coend optics between sets are in canonical
bijection with pairs of functions

    u : M × C' → M',    v : C' → C,

with composition law `eq:optic-normal-composition`

    (u₂,v₂) ∘ (u₁,v₁) = ((m,c'') ↦ u₂(u₁(m, v₂(c'')), c''), v₁ ∘ v₂).

Machine-checked here, at the strict Set level:

1. the composition is well typed (elaborated in Lean);
2. **associativity** of normal-form composition;
3. **left and right unit** laws for the identity normal form;
4. the selector substitution identity of
   `cor:feedback-coend-selection`: composing the two selected
   representatives via the composite selector
   `σ₂₁(c'') = (σ₁(g₂(σ₂(c''),c'')), σ₂(c''))` yields exactly the
   normal-form composite optic.

NOT machine-checked here (and not claimed to be): the coend
bijection itself (surjectivity/injectivity modulo the generating
relation), the empty-carrier edge cases of the adapter clause, and
the homotopy-coherent assembly of
`conj:hott-composition` / `thm:higher-cartesian-coend-normal` —
the manuscript itself states the latter as a proof obligation
(`rem:higher-cartesian-coend-scope`), so there is no theorem to
verify; the review report records the obligation verbatim.
-/

namespace OpticCoherence

/-- A Set-level optic normal form from `(M, C)` to `(M', C')`:
    a forward map `u : M × C' → M'` and a backward map `v : C' → C`. -/
structure NF (M C M' C' : Type) where
  u : M × C' → M'
  v : C' → C

/-- The identity normal form on `(M, C)`. -/
def idNF (M C : Type) : NF M C M C where
  u := fun mc => mc.1
  v := fun c => c

/-- Normal-form composition, `eq:optic-normal-composition`:

    (g.v-notation) (u₂,v₂) ∘ (u₁,v₁)
      = ((m,c'') ↦ u₂(u₁(m, v₂(c'')), c''), v₁ ∘ v₂). -/
def comp {M C M₁ C₁ M₂ C₂ : Type}
    (g : NF M₁ C₁ M₂ C₂) (f : NF M C M₁ C₁) : NF M C M₂ C₂ where
  u := fun mc => g.u (f.u (mc.1, g.v mc.2), mc.2)
  v := fun c => f.v (g.v c)

/-- **Associativity.**  For composable normal forms `f, g, h`:

    h ∘ (g ∘ f) = (h ∘ g) ∘ f.

Both sides are literally the same pair of functions once the
definitions are unfolded (Lean's definitional eta for structures and
functions closes the equality). -/
theorem comp_assoc {M C M₁ C₁ M₂ C₂ M' C' : Type}
    (h : NF M₂ C₂ M' C') (g : NF M₁ C₁ M₂ C₂) (f : NF M C M₁ C₁) :
    comp h (comp g f) = comp (comp h g) f := rfl

/-- **Left unit.**  `id ∘ f = f`. -/
theorem id_comp {M C M' C' : Type} (f : NF M C M' C') :
    comp (idNF M' C') f = f := rfl

/-- **Right unit.**  `f ∘ id = f`. -/
theorem comp_id {M C M' C' : Type} (f : NF M C M' C') :
    comp f (idNF M C) = f := rfl

/-! ## `cor:feedback-coend-selection`

Given strict-feedback data `(R₁, f₁, g₁)` from `(M, C)` to
`(M₁, C₁)` and `(R₂, f₂, g₂)` from `(M₁, C₁)` to `(M', C')` with
selectors `σ₁ : C₁ → R₁`, `σ₂ : C' → R₂`, the selected normal forms

    u₁(m,c₁) = f₁(m, σ₁(c₁)),   v₁(c₁) = g₁(σ₁(c₁), c₁)
    u₂(m₁,c') = f₂(m₁, σ₂(c')),  v₂(c') = g₂(σ₂(c'), c')

compose by `eq:optic-normal-composition`.  The composite residual is
`R₁ × R₂` with selector

    σ₂₁(c') = (σ₁(g₂(σ₂(c'), c')), σ₂(c'))

(`g₂`-residual first, `σ₂`-residual second), and the composite
strict-feedback forward map is `f₂ ∘ (f₁ × id)` (equation
`eq:feedback-comp`).  The identity below checks that the two routes
— (a) compose the selected representatives and translate, (b)
translate the composite with `σ₂₁` — give the same function; this is
the substitution step in the corollary's proof. -/
theorem feedback_coend_selection
    {R₁ R₂ M M₁ M' C C₁ C' : Type}
    (f₁ : M × R₁ → M₁) (g₁ : R₁ × C₁ → C)
    (f₂ : M₁ × R₂ → M') (g₂ : R₂ × C' → C₁)
    (σ₁ : C₁ → R₁) (σ₂ : C' → R₂)
    (m : M) (c : C') :
    -- route (b): composite forward map evaluated at the composite selector
    f₂ (f₁ (m, σ₁ (g₂ (σ₂ c, c))), σ₂ c)
    =
    -- route (a): normal-form composition of the two selected optics
    (comp
      (⟨fun mc => f₂ (mc.1, σ₂ mc.2), fun x => g₂ (σ₂ x, x)⟩
        : NF M₁ C₁ M' C')
      (⟨fun mc => f₁ (mc.1, σ₁ mc.2), fun x => g₁ (σ₁ x, x)⟩
        : NF M C M₁ C₁)).u (m, c) := rfl

/- Sanity: these checks use only definitional unfolding — no axioms. -/
#print axioms comp_assoc
#print axioms id_comp
#print axioms comp_id
#print axioms feedback_coend_selection

end OpticCoherence
