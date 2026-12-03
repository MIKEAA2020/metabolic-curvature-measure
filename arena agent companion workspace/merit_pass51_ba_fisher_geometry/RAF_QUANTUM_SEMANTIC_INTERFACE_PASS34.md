# RAF–quantum interface: exact characterization — pass 34

## What this advances

The previous answer identified an adjacent-interface construction as the first milestone toward seven-domain semantics. This pass establishes a general mathematical interface between a finite deterministic reaction-set update and a quantum channel, including its backward action on every reaction-set event. It does not assert that a biological system or the proposed predictive quantum stage implements that interface.

## Main result

Let M be any finite state set, D:M→M, and encode each state in an orthonormal basis of C^M. A CPTP map E exactly realizes D on all basis-event probabilities for every input density matrix if and only if `E*(Π_B)=Π_{D^{-1}(B)}` for every subset B. All such channels are characterized by

`E(|s><t|) = Γ_st |D(s)><D(t)|`,

where Γ is positive semidefinite, has unit diagonal, and has Γ_st=0 whenever distinct s,t have the same D-output. The proof uses a Stinespring isometry and its environment-vector Gram matrix; the converse constructs an isometry from any admissible Gram matrix. Thus the result describes every exact channel for this declared interface, not just the supplement's chosen measure-and-prepare example.

The backward maps are exactly the deterministic inverse-image maps on basis events. This does not determine the channel's action on all quantum effects: admissible Gram matrices allow different coherence behavior. Coherence between states collapsed to the same output is necessarily erased; coherence between different output labels can survive.

## A genuine obstruction to global contraction

When D is finite RAF pruning, its iterates stabilize at RAFs or the empty set. Every fixed reaction subset yields a distinct fixed basis state of every exact interface channel. More generally, a fixed density matrix must be supported on fixed reaction labels, with each coherence retained only where Γ_st=1. Hence if any nonempty RAF exists, the encoded empty set and that RAF are distinct fixed states; **no such exact channel can be a strict contraction on a metric state space containing both**.

This obstruction applies to the single exact RAF-stage realization on the stated full encoded space. It does not rule out a contracting seven-stage composite: a later stage could alter the update, or a justified invariant restriction or quotient might remove the multiplicity. Such a move must be constructed and proved rather than assumed.

## Semantic and practical limits

The encoding uses a Hilbert-space basis indexed by all reaction subsets, potentially exponential in reaction count. No physical implementation, predictive quantum channel, seven-stage feedback law, or domain-derived choice of Γ is supplied. Exact event agreement is a rigorous interface criterion, but is not an experimental identification. In particular, the existing selected food-anchor molecule channel is a different encoding and is not silently equated to this reaction-set channel.

## Verification

The proof is integrated into the main manuscript, with its scope propagated to the semantic-functorial open problem. `checks/raf_quantum_interface_pass34.py` verifies a finite CPTP example that preserves coherence across distinct fixed outputs while erasing coherence inside a collapsed fiber; this check illustrates rather than proves the general result. The main PDF rebuilt in two LaTeX passes (104 pages; supplement unchanged at 15). Searched final logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. Structural checks retain all 37 historical anchors and no missing referenced figures. The remaining seven-domain and higher-categorical realizations are open.
