# Pass 8 audit: n=4 synthetic tests A, B, C, E and Claim F

## Provenance and check scope

The archived n=4 and Claim F scripts and CSVs are pinned at commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa`, copied to `evidence/stochastic_pass7/`. `checks/n4_claims_source_audit.py` extracts the named source functions by AST and reruns their seeded synthetic calculations without executing the top-level plotting/writing code. Output and hashes are in `propagation_pass8_regression.txt`. These checks reproduce code, not independent observations or real-world predictive validity.

## A, B and C

- A generates 20 random amplitudes and Gaussian perturbations, constructs the response as (a+δ)², and fits and scores the same points. There is no train/test split. The historical plot's 'held-out' title is incorrect. Reproduced slope .99764095 and R² .99829047; manuscript caption and explanation now say in-sample synthetic fit. The user-facing proposed held-out target remains a genuine future test.
- B generates angles from the same πa² law plus noise and finds the half-turn threshold by interpolation; reproduced .9991723. It is a synthetic consistency/calibration exercise, not evidence of frame-orientation reversal or an independently observed dynamical transition.
- C explicitly plants .05 a^(3/2) in the synthetic signal; reproduced c1 3.138621, c2 .052578, and separate rotation-commutator coefficient 13.334205. Recovery is not an independent derivation of the planted term.

## E: different observables and correction-order artifact

The loop statistic uses a signed z residual and noise SD .005; the no-loop control uses nonnegative rotation-angle magnitude and drift SD .1; the noncommuting sequence uses a signed y residual and noise SD .005. The control angle is positive even for unbiased centered noise, so a large mean/standard-error ratio is not a matched zero-mean signed control. Axis-coordinate readouts require transported frames/equivariant data to support gauge invariance; fixed-axis coordinate extraction changes under conjugation (checked explicitly).

Seeded function outputs reproduce T_loop .395918, T_control 11.472526, T_noncommute 22.215623, and the mean sequence residual .005876. The source labels (πa²)²≈.079944 as the theoretical commutator bias, but its own noiseless residual is exactly zero when its prescribed correction is zero. Applying each correction immediately beside its own plane rotation instead of globally after both also gives zero noiseless residual. A new manuscript proposition proves the global-order residual has signed readout y(c)=c sin(B) cos(A)+O(c²), with R(0)=I. Three independent numerical derivative checks agree to <1e-9. This preserves a precise order-dependent algebraic effect without treating it as independent proof of a geometric or biological law.

## Claim F

Reran the pinned source trials: same-plane max numerical agreement residual 7.816e-16, distinct-axis commutator minimum .1522107 and mean 1.801484, and mean small-angle ratio .999923. These reproduce reported synthetic summaries. The same-plane residual and distinct-plane commutator are different observables; their quotient is not an equal-observable 14-order experimental separation. The previously proved exact finite-angle orthogonal-axis formula remains and its independent random numerical checks pass. Corrected a remaining introductory claim that every pair of distinct-axis rotations fails to commute and restored absolute values in the norm.

## Build/status

Full pdflatex → BibTeX → pdflatex ×2 passed, 84 pages, with no undefined references/citations, duplicate labels, overfull boxes or float-too-large warnings. Source SHA-256 `641433a39e91161fcf928fb0b08115a4dc73d02cd8eec4959ee1f85361c8df41`. Historical diagrams still contain their original labels, which the manuscript captions now qualify. Further benchmark, semantic self-reference and other cross-section propagation remains. The manuscript is not submission-ready.
