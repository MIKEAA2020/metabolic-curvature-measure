# v26 — continuous feasibility of the selected metabolic paths

## Constructive advance

v25 established an order effect in **discrete** optimizer states and explicitly did not claim safety between them. This version adds a genuine, but conditional, continuous flux-space construction:

- `prop:continuous-flux-path-v26` proves that if consecutive endpoint fluxes satisfy the same stoichiometric matrix and their endpoint box bounds, a smoothstep interpolation of both flux and bounds remains feasible at every time. It is C1 across stages. For an affine margin, the minimum along the constructed path equals the smallest endpoint margin. Endpoint mass/bound residuals propagate as uniform upper bounds along the segments. A speed formula makes the construction's dependence on chosen stage duration explicit.
- `con:metabolic-continuous-v26` applies it to all 12 L1-selected paths from v25: two iML1515 gene pairs, three depths, both orders. The smallest selected biomass margin is approximately 0.36469 relative to the selected half-WT threshold. The model endpoint mass residual is at most 9.53e−13 and recorded bound violation is zero at printed precision. The theorem gives the entire interpolated path's residual bound, conditional on those numerical endpoints. This is pathwise positivity for the selected mathematical interpolation, not for every possible physiological path.
- `prop:moving-bound-lag-v26` adds a countervailing but constructive requirement for real dynamics. The finite-gain relaxation `ẋ=−α[x−u(t)]+`, with a linearly shrinking upper bound `u(t)=1−kt`, violates the bound immediately by `(k/α)(1−exp(−αt))`. At active boundaries, a feasible trajectory must satisfy the corresponding moving-bound derivative inequality. Thus a static optimizer or naive finite relaxation is insufficient by itself to prove dynamic constraint tracking.
- `metabolic_continuous_path_v26.png` displays the two selected depth-0.125 forward/reverse biomass trajectories and their optimizer endpoints. The manuscript labels these as chosen interpolations, not biological measurements.

## Verification

`metabolic_loop/continuous_feasible_loop.py` re-solves the L1 paths and stores all endpoint vectors in `continuous_loop_selected_states.npz`, together with an automatically generated JSON summary and output log. It checks 41 samples per stage for each of the 12 paths. The sampled minimum equals the endpoint-derived minimum and the greatest sampled mass residual is 9.53e−13. Sampling is only a numerical diagnostic: the uniform feasibility and affine-margin conclusions are proved algebraically for exact or bounded-residual endpoints.

An independent scalar ODE integration gives a cap violation of 0.258956613282 at α=3, k=1, t=0.5, matching the analytical 0.258956613284. The portable script was rerun successfully from the included `metabolic_loop/` directory.

Repeated pdflatex passes succeeded. The final PDF has 138 pages; no undefined references/citations, duplicate labels, or overfull warnings were reported. A source scan found 418 labels, no duplicates and no missing standard references. Hyperref PDF-string warnings remain in the inherited source; these are not missing-reference errors. Typesetting does not certify proofs or biology.

## Scope and next step

The constructed flux velocity depends on precomputed later optimizer states, and the between-stage bounds are a declared convex interpolation. It is not a measured enzyme-controlled mechanism or a claim that cells follow this path. The half-WT margin remains illustrative, and numerical endpoints are not exact optimality certificates. The L2 paths are not promoted to continuously feasible certificates because their solver residuals and release artifacts remain materially larger. A mechanistic stateful model would need independently specified enzyme/pool dynamics, moving-constraint compatibility, measured or calibrated rates, and validation under forward/reverse protocols. The selected model's nonzero endpoint order effect still does not by itself equal smooth-connection curvature.

The v25 manuscript and all earlier versions remain unchanged. Main files: `companion_categorical_v26.tex`, `companion_categorical_v26.pdf`; supporting artifacts are in `metabolic_loop/`.
