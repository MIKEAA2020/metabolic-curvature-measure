# Exact trace-distance mixing at the RAF–quantum interface — pass 45

## Why this pass matters

The prior basin theorem constructed an equivalent metric in which pruning is contractive, while explicitly not claiming one-step contraction in physical trace distance. The new results determine the trace-distance coefficient at **every iterate**, relate it to stochastic event semantics, and show why multiplying stagewise bounds can miss an end-to-end reset. This strengthens the existing interface rather than adding another isolated model.

## Stochastic interface: a sharp lower bound

For a finite stochastic kernel P, write δ(P) for its Dobrushin coefficient, the maximum total variation distance between two columns. Suppose a CPTP channel E obeys `d_Y E = P d_X` on every input density matrix. Then its trace-distance coefficient satisfies

`δ(P) ≤ η_tr(E) ≤ 1`.

The lower bound follows by testing orthogonal basis inputs and measuring the outputs. It is sharp for every P: the dephased measure-and-prepare channel associated to P has coefficient exactly δ(P). This is an optimality statement about mathematical encodings, not evidence that physical channels are dephased.

The same statement applies to the product kernel of any finite chain of exact stochastic interfaces. Thus it can constrain a seven-stage composite **if** the relevant interface identities are actually constructed and proved; those semantic identifications remain open.

## Deterministic interfaces: an exact 0-or-1 law

For a chain of CPTP channels whose basis-event interfaces realize deterministic maps D₁,…,Dₙ, the composite has coefficient exactly 1 if `Dₙ⋯D₁` is nonconstant, and exactly 0 if it is constant. In the nonconstant case two orthogonal input labels still give orthogonal output labels. In the constant case every output density matrix has all its probability on one basis label and must equal that pure basis state. No assumption that the channels individually dephase is needed.

For any exact RAF channel E, the same dichotomy gives `η_tr(Eⁿ)` on the full state space and on every invariant pruning basin. On a basin, the first strictly trace-contracting iterate is precisely the first to send every label to its fixed RAF, and it is already a reset. Globally, some iterate is a reset exactly when there is one fixed label; the empty label and a nonempty RAF prohibit this when both are present.

This does not contradict the earlier one-step contraction in an adapted basin metric. Equivalent metrics need not have the same one-step Lipschitz constants.

## A composition lesson

For `D(0)=D(1)=0, D(2)=1`, every exact channel has one-step trace coefficient 1 but its square is a reset with coefficient 0. Consequently multiplying one-step coefficients can miss a strict end-to-end contraction. Conversely, if an exact deterministic end-to-end interface retains two distinct labels, no global strict trace contraction is possible, whatever coherent processing occurs internally.

## Validation and scope

`checks/raf_quantum_dobrushin_pass45.py` checks all 27 three-label deterministic maps over five iterates, using exact Kraus maps that can retain inter-output coherence. It verifies either the full reset on all matrix units or an orthogonal-output witness. It also checks the Dobrushin inequality for 200 stochastic kernels and 3,000 sampled distribution pairs. These computations illustrate the proofs; they do not validate biological or predictive-quantum semantics.

Re-ran the basin, contraction/fidelity tradeoff, prior quantum-homotopy checks and RAF structural audit. The revised main PDF builds to 116 pages; the supplement is unchanged at 15 pages. Searched logs contain no undefined references or citations, duplicate labels, overfull boxes or oversized floats. All 37 historical reconciliation anchors and referenced figures remain accounted for.
