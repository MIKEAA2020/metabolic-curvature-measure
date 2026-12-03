# Functorial RAF–quantum interface: constructions and obstruction — pass 38

## Purpose

The earlier interface characterized channels for one deterministic update, but an interface per map does not automatically preserve identities and composition. This pass examines that dependency directly. It provides two genuine functorial constructions, proves why a tempting broader coherent construction fails, and identifies precisely what remains of the higher-categorical program.

## 1. A complete classical–quantum categorical bridge

Finite stochastic kernels correspond exactly to channels between **dephased quantum objects** satisfying `C = Delta_Y C Delta_X`. In that category the identity is the dephasing channel on the full matrix space, not the genuine full-matrix identity. The kernel-to-channel map preserves composition and identifies backward diagonal-effect maps with ordinary stochastic pullback. Deterministic maps therefore give exact inverse-image event semantics.

This is an equivalence for the declared classical/dephased category, not for all quantum channels. It preserves probabilistic behavior, but deliberately does not preserve arbitrary quantum coherence. The nerve of the established ordinary functor is an ∞-functor between ordinary-category nerves, whose mapping spaces are homotopically discrete; it does not provide the manuscript's desired nontrivial higher optic or semantic seven-stage construction.

## 2. An honest full-channel functor for one RAF system

The distinct powers of a fixed finite RAF pruning map form a one-object category. There is a functor to actual CPTP channels on the reaction-subset Hilbert space with the **genuine identity channel** as identity and exact event pullbacks for all powers. For nonidentity pruning, positive powers use the associated measure-and-prepare channel; for the identity pruning system, use the genuine identity. Deflationarity ensures no positive power of nonidentity pruning is the identity, so the possible power relations are respected.

This establishes actual functorial behavior for one system's update monoid, not a functor for arbitrary comparisons between different systems or an experimentally identified quantum implementation.

## 3. Why the naive coherent full FinSet embedding fails

No functor can simultaneously (a) assign each finite set X its full quantum basis space C^X, (b) use the genuine identity channel, and (c) implement inverse-image basis-event pullback for **every** finite-set function and all input states.

The obstruction is already present in `f:{0,1,2}->{0,1}` with f(0)=f(1)=0, f(2)=1 and its two sections mapping 0 to 0 or 1 and 1 to 2. Exact event semantics makes the environment vectors for 0 and 1 orthogonal. Functorial recovery of identity along both sections would require the environment vector for 2 to have inner product of modulus one with both, contradicting Bessel's inequality. The result does not exclude other categories, restricted morphisms, alternative encodings, or a homotopy-coherent construction with different equivalences.

The obstruction is quantitatively robust: for the input |+>, at least one section–retraction composite must have trace error at least `(1−1/sqrt(2))/2`. Suitable exact-interface channels attain this bound on both specified test states. Coherent isometric embeddings of injections remain functorial; what fails is extending that scheme across all many-to-one functions while preserving the stated identities and event semantics.

## Reconciliation and verification

The manuscript now integrates the classical equivalence, the single-pruning-system functor, and the sharp coherent obstruction, and links them to the seven-domain and higher-categorical open problems. These results do not establish that a predictive quantum channel, biochemical process, seven-stage composition, or nontrivial higher optic has been realized.

`checks/raf_quantum_functor_pass38.py` verifies the sharp two-section example, dephased composition, and power relations for all 15 nonidentity deflationary maps on a two-reaction Boolean lattice. The checks illustrate the proofs; they do not replace them. The main manuscript rebuilt in two LaTeX passes (108 pages; supplement unchanged at 15). Searched logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. The structural audit retains all 37 historical anchors and no missing referenced figures.
