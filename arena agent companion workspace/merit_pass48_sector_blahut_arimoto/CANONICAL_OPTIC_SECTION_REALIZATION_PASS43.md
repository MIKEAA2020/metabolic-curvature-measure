# Canonical optic section action and the selected seven-map fixed point — pass 43

## Outcome

This pass supplies a genuine functorial state-space action for the cartesian homotopy-coend optic and relates the existing selected seven-map contraction to it. It also identifies the exact additional comparison needed before transferring a homotopy fixed-point claim to a domain state space.

## 1. Canonical representable action

For a cartesian optic ∞-category, the representable functor `A=Map_Opt((1,1),−)` takes `(M,C)` to a space equivalent to `Map_C(C,M)`. A normal-form optic `(u,v):(M,C)→(M',C')` sends a section h to

`c' ↦ u(h(v(c')), c')`.

Identity, composition and higher coherence follow from the representable construction. Composing it with the selected higher-feedback comparison yields a functorial selected-feedback action. The optic itself remains a morphism, not a state; this action is canonical relative to the probe `(1,1)`.

This corrects a potential overreading of the earlier text: the particular closure `R_r` is extra representative-level data, but a different, coend-invariant section action is available canonically. Agreement of the two actions requires proof.

## 2. Fixed-point comparison and obstruction

An endo-optic now supplies a precise homotopy equalizer of its section action and the identity. If a separate state-space map is coherently intertwined by an equivalence of spaces, their homotopy equalizers are equivalent by homotopy invariance of limits. An arbitrary intertwiner without equivalence is insufficient. Contractibility is not automatic: the identity optic on `(S¹,*)` yields the free loop space `LS¹`, with infinitely many components.

## 3. The selected seven-map model actually fits this action

The supplement's seven singleton-residual adapters compose to the adapter `(F,id)` on `(R^d,R^d)`. The canonical section action is therefore `h↦F∘h`; the chosen box X is invariant under the full composite, although an intermediate map can leave it.

More generally, for any nonempty topological K, complete metric X and q-contraction F:X→X, postcomposition is q-contracting on the complete uniform-metric space `C_b(K,X)`. Its unique fixed section is constant at F's unique fixed point, and evaluation and constant-section inclusion intertwine the two dynamics. For closed convex X, both uniform-topology homotopy equalizers are contractible and equivalent. The chosen uniform topology is an analytic model and is not automatically every higher mapping-space topology.

Thus the supplement's fixed point is no longer just juxtaposed with the higher-optic construction: a precise, limited comparison is proved. The selected maps still have not been identified with the seven intended domain operations, their interfaces, or a physical state space.

## Verification

`checks/canonical_optic_section_action_pass43.py` exhausts all 4,096 pairs of endo-optics and all four sections for a two-element finite example, checking functorial composition. It also checks a numerical member of the selected parameter family against the analytic sup-distance bound. These are sanity checks, not proofs of semantic applicability. The higher selected-composition and global-descent illustrations were rerun.

The revised main PDF rebuilt in two LaTeX passes (113 pages; supplement unchanged at 15). Searched final logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. Structural checks retain all 37 historical anchors and no missing referenced figures. The seven semantic interfaces, their state-space equivalence and a physically justified fixed-point interpretation remain open.
