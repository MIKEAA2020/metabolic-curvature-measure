# Internal bridge step 6 — exchange symmetry, L1 mismatch, and wall transport

## Objective and interface
Connect the step 5 exchange-antisymmetric adjustment mismatch with the earlier kink–wall transport theorem, requiring an explicit symmetry of the connection rather than matching only norms or scaling exponents. The construction is an illustrative translation model; it does not identify an actual M4a flux map or physical transport.

## Constructive theorem
`thm:symmetry-kink-wall` takes any finite-dimensional real fiber V, linear involution g, and anti-invariant vector d (gd=−d). On the plane with reflection r(x,y)=(−x,y), define

    v(x)=−d|x|/2,      A=v′(x)dy,      dp=−A,

with no reset at the wall. Away from x=0, r* A=gA, so the connection is explicitly equivariant under base reflection and fiber action. Its distributional curvature is −d δ₀(dx)∧dy and transforms covariantly as well. Around the counterclockwise rectangle of the earlier wall theorem, Δp=εd exactly, and the centered flux difference is −εd. Thus a selected order mismatch Δ_ε=εd+o(ε) is matched to o(ε); an exactly linear mismatch is matched exactly.

This also has an observable implication: for every g-invariant linear readout ℓ, ℓ(d)=0 and ℓ(p) is constant *along the entire lifted path*, although the vector displacement can be nonzero. A symmetry-invariant linear margin is therefore blind to this constructed transport, not evidence that no transport occurs.

## Obstruction and honest interpretation
The constructed kink transforms in a **twisted** manner: v(−x)=−g v(x), not generally as v(−x)=g v(x). `prop:ordinary-equivariant-kink-obstruction` proves why this matters. If an ordinary piecewise-C¹ flux kink satisfies v(−x)=g v(x), its derivative jump J is g-invariant. In the earlier exact affine wall construction Δp=−εJ, so it cannot equal a nonzero anti-invariant εd. The twisted symmetry is an explicit modeling choice, not something derived from physical flux symmetry. This obstruction prevents claiming an ordinary-symmetry identification merely because a toy construction has the right scaling or norm.

## Fully specified toy instance
In `prop:symmetric-l1-mismatch`, coordinate exchange swaps two L1 interventions and the exact sequential mismatch is ε(1/2,−1/2). Choosing this vector as d in the new wall construction gives precisely the same vector transport and the negative centered kink vector. The coordinate sum vanishes as predicted, while the L1 discrepancy is ε. This connects concrete optimization, kink, distributional wall transport and an invariant observable, but only for the selected constructed models.

## Checks and build
`checks/symmetric_kink_wall_bridge.py` verifies connection covariance away from the wall, twisted rather than ordinary flux transformation, exact vector equality for four ε values, and invariant readout cancellation. It also checks the ordinary-equivariance jump relation on selected slopes. The prior kink-wall and reconciliation anchor/figure checks were rerun; output is in `bridge_symmetry_wall_checks.txt`. These checks illustrate the proofs and are not evidence for a physical or nonabelian connection.

The relevant future-direction entry records both the construction and obstruction. Full pdflatex → BibTeX → pdflatex ×2 succeeded, 100 pages, with no detected undefined references/citations, duplicate labels, overfull or float-too-large warnings. Source SHA-256 `0073b399993cf8417bc23619779bb03848f12b238bb9a454c11388baaaf66edf`; PDF SHA-256 `1a566aedc0a088aaebe9dc78a2d937b635610dee968f442cdc2d3f2e53da1846`. The new mathematics remains appropriate for independent review.
