# Wall coefficient and application-data bridge — checkpoint 6

## What is proved in the v16 draft

For a small simple planar loop across a matched wall, with the paper's local-frame, crossing and one-sided C¹ assumptions, the new nonabelian theorem gives

`Hε = I − F+(z) Area(Σε,+) − F−(z) Area(Σε,−) + o(ε²)`.

The one-sided curvature matrices are expressed in the same frame. Their commutator contributions are included in `F=dA+A∧A`; finite-loop holonomies need not commute. For a fixed scaled shape, this supplies the actual quadratic coefficient. A separate proposition gives the ordered second-order matrix coefficient for independent resets whose limiting reset is the identity. It is an abstract algebraic coefficient, not yet an evaluated coefficient for the biological model.

Two additional exact/conditional bridges help distinguish observables:
- For abelian transport, the exponent separates into piecewise curvature integrals and the integral of the tangential mismatch (wall defect).
- If the actual sequential adjustment maps have locally uniformly convergent rescalings, the proposition in the revised manuscript gives their first-order order-mismatch coefficient. Those convergence assumptions have **not** been established for the deposited optimization models.

These proofs are an initial research pass, not independently refereed.

## What the application evidence actually says

The v22 application paper's Proposition A.5 discusses the mass of a distributional second derivative on a shrinking planar region. For a straight kink with a nonzero derivative jump, the wall's mass inside a centered disk is proportional to its chord length, hence O(ε). A centered second difference across a one-dimensional piecewise-affine kink is likewise linear in ε. Neither is automatically the holonomy of the matrix connection above.

The separately deposited M4a experiment computes `χ(ε)=||s_ij^i−s_ij^j||₁`, an **open-path** difference between sequential L1-MOMA adjustments at common final bounds. It is not itself a closed-loop matrix holonomy measurement. Recomputing fits from the deposited scalar rows, using the deposited algorithm's `χ > 10⁻⁶` cutoff and minimum of three fit points, reproduces its summary exactly:

- 76 pairs: 64 classified zero at the stated threshold, 9 fitted as slope near one, and 3 insufficient.
- The median of the **nine fitted slopes** is 0.9982407513; range 0.85727–1.24387. Depths span 0.03125 to 1. The results are finite-grid summaries, not an ε→0 theorem or nine independent proofs of a reset mechanism.
- The saved scalar rows do not supply the vector differences, normalized limiting maps, local frame, or transition matrices needed to identify a curvature or reset coefficient.

The M4c regime-dial data concern a **third observable**, a second difference of a smoothed flux map. Its summary attributes the near-two small-scale exponents to an exact convolution constructed from a measured event representation. The summary explicitly says that the fixed-node Gauss–Hermite solver evaluations cannot resolve the small-ε smooth regime. The reported exact-convolution slopes should not be described as direct small-scale solver verification.

## Checks and provenance

Independent checks, runnable from `companion_v16/` with NumPy and SciPy:
- `python checks/nonabelian_wall_coefficient.py`: integrates a matched SO(3) example with different one-sided connections and nonzero commutators. The scaled coefficient error decreases approximately linearly as ε is halved, consistent with an O(ε³) remainder in that example.
- `python checks/nonabelian_reset_coefficients.py`: tests the ordered four-factor coefficient on noncommuting matrices.
- `python checks/application_m4a_fit.py`: reproduces the published pair classifications and nine slopes from the archived CSV, without rerunning the LPs.
- `python checks/wall_defect_u1.py`: checks the abelian wall-defect identity with unequal stratum curvatures.

Evidence was downloaded from repository commit `cb7d8cac0da9090d569dc28c7a1e5da4c4360a40`; the listed copies were checked byte-for-byte against that commit:
- [Application paper v22 PDF](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/download/journal_manuscript_v22.pdf)
- [M4a source](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/scripts/m4a_scaling.py), [scalar data](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/download/m4/m4a_scaling.csv), [pair summary](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/download/m4/m4a_pairs.csv), and [experiment summary](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/download/m4/m4a_summary.json).
- [M4c source](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/scripts/m4c_regime_dial.py), [data](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/download/m4/m4c_scaling.csv), and [summary](https://github.com/MIKEAA2020/metabolic-curvature-measure/blob/cb7d8cac0da9090d569dc28c7a1e5da4c4360a40/download/m4/m4c_summary.json).

Local source/data copies and hashes are in `evidence/`. They are historical artifacts, not results generated by this revision.

## Remaining work to make the empirical bridge constructive

1. Rerun M4a with the model, solver, tie-break and software versions pinned; save both full flux vectors at every depth, feasibility and residual diagnostics, active-set signatures, and sensitivity to solver tolerances.
2. Sample smaller depths while estimating the noise floor, and test convergence of `χ(ε)/ε` and of the normalized vector differences—not merely a log–log slope. Establish tangent-map existence and selection stability mathematically or identify failures.
3. Specify a physically meaningful state bundle, connection and wall/reset maps for the same adjustment protocol. Derive an intertwining relation between that transport and the measured optimization dynamics; calculate its actual matrix coefficient and compare with independent data.
4. Keep the static flux-map measure, sequential order mismatch, and smoothed second difference as separate measurements unless an explicit theorem connects them. Review and revise application-paper language that equates these quantities or attributes a 76-pair slope to the whole panel.
