# Pass 7 audit: fatigue stress grid and n=4 matrix product

## Scope and evidence

Retrieved archived scripts and CSVs at commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa` into `evidence/stochastic_pass7/`. The two new checks extract functions from those files via Python AST and run them without executing their top-level output-writing code. Source hashes, seeds and outputs are recorded in `propagation_pass7_regression.txt` and `propagation_pass7_n4_regression.txt`. These are numerical reproductions of the deposited synthetic code—not independently collected observations, independent data, or biological validation.

## 1. Full 55-cell stress grid and prior contradiction

`checks/stress_grid_reconcile.py` reruns all 55 cells of 200 seeded runs each. All archived summary quantities agree to their deposited four-decimal precision and all classification labels match. The operating (df 3, scale 0.01) confirmation fraction is 1.000; (df 2, scale 0.02) is 0.945; (df 3, scale 0.02) is 0.965. This confirms that the former uniform 0.985 lower bound was false; it was not merely a visual rounding question.

In the actual script, predicted time is the first k with sum(F_j)>1; observed time is the first k with product(1-F_j)<exp(-1), using the same random increments. This is an internal comparison between two functionals of one synthetic trajectory, not an independent empirical observation. Infinite times are assigned when no crossing occurs within 200 loops; such runs count against the confirmed fraction, and reported means are conditioned on both times being finite. The Student-t argument called sigma is a scale, not standard deviation: for df>2 SD=scale*sqrt(df/(df−2)); at df≤2 variance diverges. The manuscript and caption now state these distinctions.

Because unbounded noise permits negative increments or increments greater than one, the product can exceed a conventional viability range or become negative. In the reproduced df=3, scale .01 cell, 83/200 runs have a negative increment by the first of the two crossings. In df=1.5, scale .10, 43/200 first product-threshold crossings occur at a negative product. These are fixed-seed diagnostics of the stipulated model, not prevalence estimates. The manuscript now proves a conditional positive-increment product inequality and an ordering of coupled hitting times; the hypotheses do not hold almost surely for the unbounded-noise code.

## 2. n=4 Claim D: trace is not a rotation angle

The archived `claim_d_n4` multiplies P_k=∏(I−F_j T_z), then applies the SO(3) trace-angle formula to P_k. But each nonzero factor scales the xy plane by sqrt(1+F_j²), so the product is generally not orthogonal or in SO(3). Exactly, the xy complex multiplier is ∏(1−iF_j), with radius ∏sqrt(1+F_j²) and angle −sum arctan(F_j); the clipped trace expression is arccos(clip(r cos θ)), not the polar rotation angle. Replacing factors by exp(−F_j T_z) would yield rotations but would be a different model.

`checks/claim_d_n4_source_audit.py` reproduces the archived K_pred=29 and trace-derived K_obs=30. For the same increments the actual polar rotation angle first exceeds 1 at step 29; at step 30 it is 1.034671, the archived trace-derived value is 1.022646, and ||PᵀP−I||_F=0.057612. The manuscript now proves the exact product formula, changes the table label to K_trace, and qualifies the embedded figure label.

## Checks, build and remaining work

The prior Brownian-area check was rerun successfully. Full pdflatex → BibTeX → pdflatex ×2 build succeeded (83 pages) without undefined references/citations, duplicate labels, overfull boxes or float-too-large warnings. Source SHA-256 `2d57cc2c387e5ef592d29e3de7f1558695b49df0fb8b941d5cd15ebd15060a96`. Other n=4 claim arms and broader benchmark/self-reference propagation remain to be checked; this manuscript remains not submission-ready.
