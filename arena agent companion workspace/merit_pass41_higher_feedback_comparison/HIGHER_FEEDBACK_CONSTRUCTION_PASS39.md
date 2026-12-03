# A finite coherent feedback category and coend comparison — pass 39

## Outcome

This pass moves the higher-feedback program beyond the previous finite simplicial illustration. It constructs an actual ∞-category for finite strict-feedback representatives, including nontrivial residual automorphisms, and a selector-dependent ∞-functor to ordinary finite-set coend optics. It also proves that this particular comparison is not an equivalence.

## 1. Coherent composition with residual symmetries

Objects are pairs of finite sets. A mapping groupoid has strict-feedback representatives `(R,f,g)` as objects and residual bijections preserving both maps as arrows. Composition uses the product of residuals and the existing forward/backward composition. A finite-ordinal product convention makes composition and units strict at the simplicial-category level. Nerving the hom-groupoids and taking the homotopy-coherent nerve yields an ∞-category; its mapping spaces are 1-types and may have nontrivial π₁. For singleton interfaces with a two-element residual and constant maps, the residual symmetry group is S₂.

This resolves a concrete finite, groupoid-enriched fragment of coherent strict-feedback composition. It does not establish the full conjecture for arbitrary higher base categories or arbitrary higher residual equivalences.

## 2. A compositional selector and comparison

For representatives additionally equipped with a selector `r:C'→R`, the composite selector is `(r1(v2(c'')), r2(c''))`, where `v2` is the selected backward map of the second representative. This selection is compatible with residual isomorphisms, units and associative composition.

The resulting selected ∞-category maps to the nerve of the **ordinary** finite-set coend-optic category via `u(m,c')=f(m,r(c'))` and `v(c')=g(r(c'),c')`. The comparison is an ∞-functor and is surjective on components of each mapping space: a coend normal form `(u,v)` can be represented with residual `C'` and the identity selector. This includes empty finite sets.

## 3. Exact comparison obstruction

At singleton interfaces, a selected three-element residual with constant maps and a selector fixing one residual element has automorphism group S₂. The corresponding ordinary coend-optic hom-set is a singleton. A one-element residual also maps to the same optic but is not isomorphic to the three-element residual. The comparison therefore loses both component distinctions and higher automorphisms and is not an equivalence.

This obstruction concerns the constructed comparison to the nerve of **ordinary** coend optics. It does not prove that no comparison or equivalence exists with a separately constructed homotopy-coherent coend optic ∞-category, a different residual equivalence, or a different model.

## Verification and remaining work

`checks/higher_feedback_selected_pass39.py` checks associativity and coend-normal-form composition on 100 seeded finite examples and verifies the selected S₂ residual symmetry. These are sanity checks; the construction and comparison are proved in the manuscript. The main PDF rebuilt in two final LaTeX passes (109 pages; unchanged supplement 15). Searched final logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. The structural check retains all 37 historical anchors and no missing referenced figures.

The seven semantic interfaces, their domain-derived selectors, the general higher-base construction, the homotopy-coherent coend comparison and a meaningful seven-optic fixed-point type remain open. The constructed finite result is not a physical realization.
