# Conserved sectors and a finite rate–distortion update — pass 48

## Outcome

The proposed perturbation arc named a Blahut–Arimoto update but did not specify its source, alphabet, cost, update or backward map. This pass constructs a **conditional finite Shannon-model interface** from the measured charge sectors of pass 47 to a block-preserving rate–distortion update. It does not identify the chosen Shannon quantities with the manuscript's single-string algorithmic rate–distortion distance or its smooth finite-code surrogate.

## Typed source, update and conserved labels

Let finite source and reproduction alphabets have a common sector label C, and restrict channels to reproduce the source sector exactly. Fix a strictly positive source distribution p, finite within-sector costs d, and λ>0. A reproduction prior q is initialized with the same sector masses `p_c` and updated by

`W_q(y|x) ∝ q_y exp(−d_xy/λ)` within x's sector, and `q'_y = Σ_x p_x W_q(y|x)`.

The update preserves every sector mass and stays positive on the stated interior. Applied to pass 47's sector-refined measurement, choosing the measured law as both the initial reproduction prior and the fixed source law gives an explicit route into the fifth arc. The source is held fixed throughout the BA iteration. The source law, costs, allowed sectors and λ are selected inputs, not inferred biological data.

Because C is determined by both input and output, the exact information identity is

`I(X;Y) = H(C) + Σ_c p_c I(X;Y | C=c) ≥ H(C)`.

Therefore exact retention of sector identity has an information cost of at least H(C), and the remaining optimization separates into conditional sector problems. The manuscript now proves the two KL-descent identities for the finite alternating update.

## Perturbation and uniqueness

If allowed-pair costs change by at most η uniformly, a single output-prior update changes by at most `η/(2λ)` in total variation; the optimal constrained objective value changes by at most η. These bounds do not assert that the iterated update contracts or that its optimizer is unique. With zero within-sector cost, the prior update is the identity: every admissible prior is fixed, and there can be a continuum of fixed points. Under an explicitly stated invertible-Jacobian condition, the implicit-function theorem instead supplies a locally unique smooth fixed-point branch.

## Backward typing and limits

For fixed source and cost, the backward effect map is `W_q* a`, with the generating prior q explicitly carried alongside the effect. This gives a well-typed one-step Set adapter. The stored prior and an independently evolved forward prior are not automatically synchronized in a repeated optic composite; a posterior decoder and feedback law are still missing. The present bridge is therefore a partial construction, not the complete fifth-stage semantic optic.

## Verification

`checks/sector_blahut_arimoto_pass48.py` checks sector-mass conservation, BA objective descent, the conditional-information identity, 1,000 finite distortion perturbations, the zero-cost nonuniqueness case, and the backward effect expectation identity. The checks illustrate the proofs, not physical semantics. The prior sector and quantum–IFS checks and the structural RAF audit were rerun.

The main PDF rebuilt at 122 pages; the supplement remains 15 pages. Searched logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. Structural checks retain all 37 historical anchors and referenced figures. The proposed-interface and Noether remarks now distinguish this finite Shannon construction from the unconstructed semantic arc and algorithmic distance.
