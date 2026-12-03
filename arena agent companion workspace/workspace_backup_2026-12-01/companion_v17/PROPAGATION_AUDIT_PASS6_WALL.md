# Pass 6 audit: historical wall simulations

## Scope and provenance

Retrieved historical scripts and outputs from repository commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa` into `evidence/wall_pass6/`. `checks/wall_source_audit.py` parses and executes selected archived function definitions without executing their top-level code or overwriting outputs. It compares them with independent signed-area and matrix formulas. Hashes, exact cases and results are in `propagation_pass6_regression.txt`. This is targeted source and function-level testing, not a complete rerun of every archived wall figure or a verification of physical or matched-gluing hypotheses.

## 1. Triangle sign: resolved

Vertices (0,+ε), (+ε,-ε), (-ε,-ε) have shoelace signed area -2ε²: the loop is clockwise, contrary to the archived script's counterclockwise label. For its explicit convention `dU/dt = -A(gamma-dot)U`, the zero-reset result is `exp(+2F ε² Tz)`, not the archived printed `exp(-2F ε² Tz)`. At F=2, ε=.2, its function differs from the printed target by 0.45062 and from the correct target by about 1.4e-13. The archived script prints PASS unconditionally after printing the numeric difference. Its analytic and numeric *nonzero-reset* functions agree in the two selected test cases, but that is a different check and does not repair the wrong abelian target. The manuscript now states these facts and correct sign.

## 2. CO(3) pure scaling: second sign error

The counterclockwise rectangle enters at x+ with inverse reset and exits at x- with forward reset. With beta(x)=b x and alpha=0, the scalar factor is exp(beta(x-)−beta(x+)) = exp(-b ε), not the archived printed exp(+b ε). The source computes its expected numerical matrix using the *accumulated* scaling log, which already has the minus sign, rather than the stated plus-sign target. At F=2, b=.4, ε=.2, source output is within 7e-14 of the minus-sign formula but 0.2774 from the printed plus-sign formula. Corrected manuscript.

## 3. Shape refinement is not smooth-curve refinement

The nominal 2,000- and 8,000-step computations both linearly subdivide the same initial 200-vertex circle or ellipse polygon; the so-called analytic reference invokes the same transport routine. Small discrepancy only establishes implementation/subdivision consistency on that fixed polygon, not a comparison with the smooth curve. At ε=.8, F=2, no resets, the source differs from exact smooth-circle transport by 9.3541e-4 and smooth-ellipse transport by 4.6770e-4, while agreement with the exact polygon-area formula and the same-polygon finer subdivision is around 1e-13. The archive prints an unconditional PASS, so it is not evidence of 1e-10 smooth-area recovery. A new manuscript proposition proves the exact signed-polygon transport, ellipse 200-gon area, Frobenius discrepancy, and O(n^-2) behavior for genuine polygon refinement.

## 4. Crossing detector and noncommutativity witness

The script checks `y1*y2 < 0`. A closed diamond whose transverse crossings occur exactly at sampled vertices has two geometric crossings but the source function reports zero. This is a limitation of that discretization, not a failure of the wall theorem. The reported rectangular off-diagonal H[0,2] alone is not a noncommutator witness: with F=0 it is exactly -sin(a1 ε), even though all stratum transports are identities. The previous claimed O(a1 F ε³) mixing slope is false for that observable; the leading reset term is O(a1 ε). Source formula tests confirm it. Order comparisons or a defined reset baseline are needed for a noncommutativity interpretation.

## Integration and remaining questions

Replaced dependent numerical claims in the manuscript; preserved matched-wall theorems under their hypotheses and the nonabelian reset program. The historical plots still illustrate a stipulated reset model but cannot independently establish matched wall gluing or arbitrary geometry. Full pdflatex → BibTeX → pdflatex ×2 build passed: 83 pages, with no undefined references/citations, duplicate labels, overfull boxes or float-too-large warnings. Source SHA-256 `fd69098507e8ebbd413fd0aa0851652481bd99908733296f4de7780e8af5deb7`. Other historical scripts and application measurements have not been fully revalidated; manuscript remains not submission-ready.
