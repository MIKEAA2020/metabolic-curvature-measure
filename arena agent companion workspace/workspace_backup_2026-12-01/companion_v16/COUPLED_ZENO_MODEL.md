# Explicit coupled predictor–Zeno model — checkpoint 8

## Construction and result

The revised manuscript defines one concrete mean-field predictor: it reads POVM outcome probabilities from a projected state, applies a total-variation nonexpansive classical decoder, and uses the resulting probabilities to mix prescribed feedback target states. The decoder may be nonlinear; a binary example is R(p₀,p₁)=(p₀²/2, 1−p₀²/2).

At each interval τ, a state-dependent feedback update with strength 1−exp(−λτ) is followed by full unitary evolution and a projective measurement, conditioned on remaining in the selected subspace. The strength scales with τ, so feedback and Zeno evolution both survive a fixed-total-time limit.

Under the stated finite-dimensional, fixed-projector, bounded-Hamiltonian and strictly contractive target assumptions, the new theorem proves:

1. For sufficiently small τ the conditioned update is a contraction and has a unique fixed point.
2. At fixed total time, the repeated updates converge uniformly to the explicitly stated feedback–Zeno ODE.
3. That flow is contractive at rate at least λ(1−a), has a unique stationary state, and the finite-interval fixed point converges to it at O(τ).
4. The probability of surviving every postselection in a fixed time tends to one as τ decreases.

The proof uses a tighter normalization estimate than the earlier generic 2L/q bound. It is an initial derivation and has not received independent review.

## Sanity check

Run `python checks/coupled_zeno_feedback.py` with NumPy and SciPy. It uses a three-level Hamiltonian with leakage, a rank-two projection, and the nonlinear binary decoder above. For fixed total time 2, halving τ from 0.1 to 0.00625 reduced trace-distance error against numerical ODE integration from 0.009815 to 0.000589; success probability increased from 0.94658 to 0.99651. This is one constructed example, not a re-execution of the deposited Claim G experiment or independent proof.

## Limitations and connection to original aims

- The state-dependent rule requires predictor probabilities supplied by an ensemble, an estimate, or another explicitly modeled classical information source. It is not a physical operation that reads a single unknown state without disturbance.
- This is a newly constructed explicit predictor model, not yet a derivation of the paper's actual seven-domain arc. No evidence currently establishes their equivalence.
- The optic–quantum intertwiner remains to be constructed, and the paper's specific semantic interpretation of the POVM, decoder, target states, and rate remains open.
- Earlier Claim G reproduction checks a different single-interval protocol; it neither validates nor falsifies the new model.
