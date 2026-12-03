# Brownian area and loop closure — merit pass 23

## Reconciliation

The previous exact calculation concerns an open Brownian-perturbed path and correctly warns that it does not automatically give closed-loop holonomy. The manuscript had left any specified closure to a new calculation. This pass supplies one such calculation without asserting that it is the experimental closure, a physical feedback law, or a nonabelian holonomy model.

## Result

Close the perturbed path by the straight segment from its random endpoint to its initial point. The closing segment adds exactly -a sigma W_2(1)/2 to the oriented area. The first-chaos coefficient therefore changes from G to G-W_2(1)/2 and its variance changes from 5/4 to 2; the second-chaos area term and its variance 1/4 remain the same. The exact mean remains pi a^2.

Under the previously declared ansatz sigma^2=nu a, the closed-path variance is 2 nu a^3 + nu^2 a^2/4, with crossover a=nu/8 rather than the open-path nu/5. Both laws still have total standard deviation asymptotic to (nu/2)a as a approaches zero. This demonstrates why specifying the closure matters; it is not a universal closed-loop statement. The closing segment is selected from the observed endpoint and is not assumed to be an adapted dynamical controller.

## Verification

An independent seeded 12,000-path, 1,000-step finite-grid check estimated open first-chaos variance 1.2251 (target 1.25), chord-closed first-chaos variance 1.9800 (target 2), and area variance 0.2556 (target 0.25). See `checks/brownian_chord_pass23.py` and output. This simulation is a sanity check, not the proof or an empirical recovery of the historical experiment.

The text propagates the closure distinction into Claim C. Structural checks retain all 37 historical anchors with no missing/duplicate local labels or absent figures. The main PDF compiled in two final LaTeX passes (98 pages); the unchanged supplement is 15 pages. No searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings appeared. The broader manuscript merit audit remains unfinished.
