# Full one-dimensional V6 reference-path certificate

## Claim and scope

All seven straight intervals between the eight fixed physiological anchors in `(q_glc, q_O2)` have sequential LP primal--dual convex-interpolation certificates for stages 1–3. The endpoint primal and dual witnesses establish an affine optimal value and affine optimal primal solution on each interval, conditional on the sequential RHS formulas remaining on fixed affine branches. Independent reconstruction verifies those formulas and all saved witnesses. Stage 3 additionally has a full-column-rank active-constraint matrix on each interval after fixing variables with positive interpolated bound prices; this establishes a unique selected flux vector on each segment to the numerical tolerances. Since adjacent segments share the same anchor solve, the path selector is continuous at the seven joins.

This is a certificate **along the specified one-dimensional reference path only**. It does not establish selector uniqueness or continuity in an open two-dimensional neighborhood outside the eight existing corner triangles, or on another path/environment. The local two-dimensional Jacobian/split certificate remains restricted to the eight triangles at four nonzero corners.

## Exact protocol

- Eight anchor uptake pairs, in order: `(5,22)`, `(4.2,18.5)`, `(3.4,15)`, `(2.7,12)`, `(2,9)`, `(1.5,7)`, `(1.2,5.5)`, `(1,5)`.
- Seven linear segments between adjacent anchors; all endpoint LPs use the locked seed-20240901 V6 engine, HiGHS 1.16.0 simplex, presolve disabled, and explicit primal/dual feasibility tolerances `1e-7`.
- Lex stage tolerances remain `1e-9`: biomass lower pin `max(original_biomass_lb, mu - 1e-9*max(1,|mu|))`; stage-3 pFBA cap `s2 + 1e-9*max(1,|s2|)`.
- Across the full path, growth values range `0.0864786–0.4846534` (inside the absolute-tolerance branch), and pFBA values range `80.2317–355.2498` (inside the relative-tolerance branch). The varying uptake split bounds keep their signs on each full interval; the independent reconstruction confirms exact endpoint LP bounds and consistent affine branches.

## Independent results

- All 7 intervals pass endpoint primal feasibility, stationarity, duality-gap, dual-sign, and cross-endpoint complementarity checks for all 3 LP stages.
- Independent worst residuals: primal rows `2.94e-13`; stationarity `2.82e-12`; dual gap `9.34e-10`; cross-complementarity `6.04e-10`. Bound violations are zero.
- Independent LP-bound reconstruction error is exactly zero.
- Stage-3 active matrices have full structural column rank on all 7 intervals. Minimum sparse-Gram LU pivot is `1.3908e-5`.
- Fresh midpoint LP solves match endpoint-interpolated growth, pFBA, and stage-3 flux to maximum absolute errors `2.22e-16`, `2.36e-12`, and `3.41e-12`.
- All 57 stored 8-fold path flux vectors are covered by the certified segments and agree with endpoint-affine interpolation to at most `5.42e-12`. At the two intervening collinear anchors, one-sided flux derivatives match to `2.12e-12` and `4.76e-12`, respectively; no extra map kink is detected there.
- Together with the local 2D corner triangles, the map/path split is supported along the **entire specified reference path**, to numerical tolerance. This does not promote the local 2D map certificate into a global parameter-space theorem.

## Artifacts and rerun

- Generator: `/home/user/certify_v6_reference_path_segments.py`
- Saved endpoint primal/dual witnesses: `/home/user/v6_reference_path_segment_witnesses.npz`
- Generator report: `/home/user/v6_reference_path_segment_certificates.json`
- Independent checker: `/home/user/verify_v6_reference_path_segment_certificates.py`
- Independent report: `/home/user/v6_reference_path_segment_independent_check.json`
- Console log: `/home/user/v6_reference_path_segment_certification.log`

Run:

```bash
/home/user/.venv/bin/python /home/user/certify_v6_reference_path_segments.py
/home/user/.venv/bin/python /home/user/verify_v6_reference_path_segment_certificates.py
```
