# RAF–quantum optic action and equivariant homotopy — pass 44

## Objective and outcome

The previous pass constructed a canonical action of cartesian optics on section spaces. This pass connects it directly to the exact RAF–quantum interface developed earlier, rather than inserting another unrelated example. The resulting equivalence is meaningful as a comparison of dynamical spaces but is deliberately **not** a physical equivalence of classical and quantum systems.

## Exact intertwining

For a finite reaction-subset label set M and deterministic pruning D, let P(M) be the probability simplex, Q(M) the density matrices, i the diagonal encoding, d the operation of taking diagonals, and Δ=i∘d. For any CPTP map E satisfying the established exact event-pullback condition, not merely a chosen measure-and-prepare map,

- `d E = D_* d` and `E i = i D_*`;
- `d i = id` and `E Δ = Δ E`;
- `H_t(ρ)=(1−t)ρ+t Δρ` is a strong deformation retraction onto the diagonal states and commutes with E at every t.

Thus the classical and quantum dynamical spaces are equivariantly homotopy equivalent as N-actions. Their singleton-backward-carrier adapter optics act on their canonical section spaces as D_* and E respectively; the encoding and decoding are actual intertwining adapter maps. This supplies the missing comparison between the pass-34 exact event interface and the pass-43 section-action machinery.

## Fixed points: a consequential distinction

For finite deflationary RAF pruning, the ordinary fixed classical states form the simplex on the fixed reaction subsets. The fixed quantum-state space strongly deformation retracts onto that simplex, though additional fixed coherences can exist. If any nonempty RAF exists, the empty set and that RAF give distinct fixed states, so neither full-space update is a strict contraction in any separating metric.

Nevertheless, the topological homotopy equalizers of the identity and the classical or quantum update are contractible: both state spaces are convex, and the equivariant comparison induces equivalences between those homotopy equalizers. **Homotopy fixed-point contractibility therefore does not establish unique ordinary equilibria or contraction.** This reconciles the earlier null-homotopy theorem with the RAF obstruction rather than treating them as competing claims.

## What the result cannot preserve

Equivariant homotopy equivalence is much coarser than operational quantum equivalence. For identity dynamics on n basis labels, a uniform pure superposition and its diagonal state encode the same classical distribution, yet their trace distance is `1−1/n`; the superposition projector distinguishes them with probabilities 1 and 1/n. The retraction therefore does not give mutually inverse quantum channels or capture all quantum effects. It does not establish a predictive quantum interpretation, biological physical semantics, or the other seven-domain interfaces.

The action uses spaces underlying finite-dimensional state spaces. An identity-channel functor on the monoid of one pruning map exists under pass 38's separate construction; the present equivalence is stated for the N-action of any exact channel and does not claim that all such channels descend to the quotient monoid of distinct powers of D.

## Verification and reconciliation

`checks/raf_quantum_optic_homotopy_pass44.py` constructs an exact channel with surviving inter-output coherence and checks its Kraus completeness, event pushforward, dephasing commutation, and 21 points of the equivariant homotopy. It verifies a family of distinct fixed distributions and the coherence trace-distance formula for n=2 through 8. These numerical checks illustrate, rather than replace, the algebraic proofs.

Passes 34, 36, and 43 checks and the structural RAF audit were rerun. The main PDF rebuilt at 114 pages; the supplement remains 15 pages. Searched logs report no undefined references/citations, duplicate labels, overfull boxes or oversized floats. All 37 historical reconciliation anchors and figure references remain accounted for. Earlier remarks were updated to distinguish the new state-space optic action from the discrete nerve and from a full coherent-channel functor.
