# V30: conditional dynamics and quantitative tracking

## New bridge

The manuscript now proves a tracking estimate for an absolutely continuous feasible trajectory satisfying the moving-set normal-cone inclusion x' = -k(x-r)-n+d, n in N_C(x), with a feasible absolutely continuous reference r. The estimate is `||x(t)-r(t)|| <= exp(-kt)||x(0)-r(0)|| + integral exp(-k(t-s)) (||r'(s)||+D(s)) ds`. The normal-cone sign yields contraction even at active constraints. It gives explicit transfer conditions for an affine margin and for the sign of a two-protocol endpoint difference.

The result is conditional: it assumes the feasible solution exists; no existence or uniqueness theorem was proved for the archived time-dependent polyhedra. The normal reaction is an ideal hard-constraint controller, not an experimentally demonstrated mechanism. The controller is causal given its current inputs, but its reference paths were planned using precomputed endpoints. Exact feasibility is assumed in the theorem, while archived states are floating-point approximations with small residuals. The selected-order effect remains selector dependent.

## Numerical implications

For the 12 v26 L1 paths and equal duration T per stage, define K=kT; zero initial error and disturbance are assumed. Unit-stage maximum L2 speed divided by minimum selected reference biomass margin yields sufficient all-times positive-margin thresholds K=0.6253 to 30.5229. This calculation uses the uniform speed bound; strict inequality and exact assumptions are needed. It does not establish that these rates are physiologically meaningful.

At depth 0.125, the coarse uniform-speed endpoint sign thresholds are K>2224.82 (sdhD–nuoG) and K>1656.27 (zwf–gnd). A much sharper use of the *full convolution*, accounting for relaxation during the two release stages and retaining their actual tiny floating-point displacements, gives numerical roots 2.861629 and 2.673465, respectively. Across all six pair/depth cases the roots range 2.673465–2.861629. Strictly larger K is sufficient under the theorem's assumptions, but rounded numerical roots are not certificates: choose a safety buffer. These endpoint thresholds do not imply the all-times margin threshold, and rely on equal nonzero stage durations and relaxation continuing during release.

A separate unconstrained lag simulation x'=-k(x-r) is not the normal-cone dynamics. At K=100 all 12 paths violate a moving box bound at sampled times, with per-path maximum sampled violations from 4.33e-5 to 2.79e-3. At K=1000 the range is 4.41e-7 to 2.84e-5, still all 12. There are 201 samples per stage; the maxima need not capture the continuous-time maxima. This illustrates why ideal constraint reactions cannot be dropped from the hypothesis.

The one-dimensional moving-cap witness is analytically constructed and independently checks the unconstrained ODE. Its normal reaction is active after a computable hitting time, showing the proposed model is not vacuous. It does not validate metabolic kinetics.

## Files and reproducibility

- `dynamical_tracking_bridge.tex`: theorem, proof, witness, quantitative results and caveats.
- `metabolic_loop/tracking_dynamics_check.py`, `tracking_dynamics_results.json`, `tracking_dynamics_output.txt`: selected path bounds and unconstrained lag diagnostics.
- `metabolic_loop/endpoint_convolution_check.py`, `endpoint_convolution_results.json`, `endpoint_convolution_output.txt`: stagewise convolution bounds and numerical roots.
- `metabolic_loop/tracking_toy_check.py`, `tracking_toy_output.txt`: independent scalar ODE and analytic cap check.
- `companion_categorical_v30.tex` / `.pdf`: integrated manuscript.

No biological data were collected. Future work: prove or disprove existence/uniqueness for these moving stoichiometric box sets, simulate the specified inclusion with a convergent and feasibility-aware scheme, certify or rigorously bound the reference residuals, independently constrain relaxation times, and investigate selector-independent optimizer bounds.
