# Finite-margin and pathwise merit examination — pass 8

## Adjudication

The earlier pass correctly separated the special choice h_j=b-r_j from the independently defined Bregman and physical margins. Its exact active-envelope identity remains valid for that chosen margin, but does not establish an application identification. The pathwise certificate likewise requires all-branch derivative and auxiliary-variation bounds independent of curvature. Those selected constructions and their inactive-branch counterexample remain in the supplement.

On the other hand, an important part of the switch-loop argument does not depend on the selected envelope at all. Leaving that fact embedded only in the toy-margin section would unnecessarily narrow a genuine dependency. The main manuscript now proves it for an arbitrary finite family of smooth positive margins.

## General result added

For the minimum of finitely many margins, including ties, the relative endpoint loss on a small loop has leading coefficient equal to the largest positive curvature-induced erosion among the margins active at the starting point, divided by their common initial value. For a unit coordinate bivector this is bounded by the main manuscript's full-family ratio curvature. The proof uses the positive gap to every initially inactive branch, Taylor expansion on the finite active set and the Lipschitz positive-part map.

The result assumes the same local small-loop expansion, returned base, and fixed auxiliary state as stated. It does not claim equality with the full-family curvature, control of inactive branches at finite loop sizes, physical identification of the minimum, or safety along the path. An auxiliary endpoint change needs a separate bound. The existing general pathwise proposition remains the independent route under its own hypotheses; a pathwise result is not inferred from the endpoint formula.

## Verification

An exact-rational check in `checks/minimum_margin_endpoint_check.py` verifies a tied example where the asymptotic active coefficient is 1/2 and the full-family bound is 100/3; the initially inactive branch becomes minimal at a larger displacement. Output is saved in `minimum_margin_endpoint_checks.txt`. This sanity check is not a substitute for the proof or application validation.

Main and supplement compiled successfully, 91 and 15 pages respectively. Final logs contain no matches for undefined references/citations, multiply defined labels, overfull boxes or oversized floats.

## Remaining scope

The independent physical/application margin, applicable transport law, inactive-branch bounds and pathwise conditions must still be established. The baseline Bregman obstruction and the distinction between raw envelope and ratio curvature remain intact. This is a targeted pass, not completion of the manuscript-wide merit audit.
