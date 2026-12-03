# Cartesian homotopy-coend optics over higher bases — pass 40

## Outcome

The previous pass constructed finite groupoid-enriched feedback and compared it only with ordinary coend optics. This pass constructs the **cartesian homotopy-coend optic** over an arbitrary small ∞-category with finite products, identifies its mapping spaces, and completes the finite comparison against that higher target. The general strict-feedback-to-coend comparison and domain semantics remain open.

## General normal form

For interface pairs (M,C), (M',C') in a small cartesian ∞-category, the homotopy coend

`∫^R Map(M×R,M') × Map(C',C×R)`

is naturally equivalent to

`Map(M×C',M') × Map(C',C)`.

The proof uses the product decomposition `Map(C',C×R) ≃ Map(C',C) × Map(C',R)` and the ∞-categorical co-Yoneda lemma. This is a homotopy equivalence of spaces, not merely equality of sets. The smallness assumption makes the coend size explicit; a universe convention can handle larger examples.

For coherent composition, the manuscript separately constructs the normal-form ∞-category as the Grothendieck construction of the context-indexed co-Kleisli ∞-categories for `−×C`. Cartesian diagonals provide coherent composition, and the natural co-Yoneda equivalence identifies the resulting mapping spaces and composition with the declared homotopy coends. Thus the coend optic construction is not merely a list of candidate hom-spaces.

The result retains genuine higher information in a non-discrete base: for the ∞-category of spaces, the optic mapping space from `(*, S¹)` to `(*, *)` is equivalent to `S¹` (with an appropriate universe convention).

## Finite feedback comparison

For the nerve of FinSet, the target homotopy-coend mapping spaces are homotopically discrete by the normal form. Hence the selected finite feedback comparison from pass 39 is a comparison to this actual cartesian homotopy-coend target as well. Its residual S₂ automorphism cannot survive as a target loop, and the comparison is not an equivalence. This is an obstruction to that specified comparison, not a proof that every possible feedback/coend comparison fails.

## Reconciliation and limits

The manuscript's future-directions section now distinguishes the cartesian coend problem solved here from the still-open general higher strict-feedback category and comparison. In particular, the results do not provide domain-derived selectors, the seven semantic interfaces, a physical quantum predictor, or the claimed seven-optic fixed-point type. The finite feedback groupoid and the general cartesian coend category remain distinct constructions.

`checks/homotopy_coend_yoneda_pass40.py` illustrates the representable residual slice and residual reparameterization on finite sets. It does not prove the ∞-categorical co-Yoneda lemma; the manuscript's derivation depends on that standard theorem and the coherent co-Kleisli/Grothendieck constructions. The main PDF rebuilt in two final LaTeX passes (110 pages; unchanged supplement 15), with no searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings. Structural checks retain all 37 historical anchors and no missing referenced figures.
