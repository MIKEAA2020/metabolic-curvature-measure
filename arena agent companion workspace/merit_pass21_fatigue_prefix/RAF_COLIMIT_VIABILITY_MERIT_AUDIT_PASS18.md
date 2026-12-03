# RAF colimits and viability merit examination — pass 18

## Reconciliation and adjudication

The Set/adapter/coend colimit results remain valid under their stated diagram and category hypotheses; they do not by themselves produce physical dynamics, a viability functional or a curvature identification. The former viability proposition imposed monotonicity, directed continuity and a lower bound at every stage simultaneously, although its conclusion can follow from either of two independent routes. Conversely, none of these assumptions is automatic merely because RAF sets are nested.

## Strengthening and limitations made explicit

- The union of any nonempty family of RAFs is a RAF: every reaction retains its food-reachable reactants and catalyst by closure monotonicity. Directedness is needed for the directed-limit route, not for this union fact.
- Replaced the overconstrained viability inheritance statement by two sufficient routes: one stage meeting the bound plus comparison with the union (inclusion-monotonicity is sufficient), or an eventually common lower bound plus convergence of the functional net. The first needs no continuity; the second needs no monotonicity.
- Added an infinite-stage example where every stage has a strictly positive value and the values converge, but the union's limiting value is zero. Thus stagewise positivity is not a uniform positive margin.
- Added a finite two-reaction, food-catalyzed RAF example with prescribed open dynamics in which an added reaction lowers the positive steady concentration from 1 to 1/2. This shows that a natural steady-state functional need not be monotone under reaction inclusion. The example is not a claim that additions generally damage biology.
- Updated the later inheritance remark to reflect the independent routes and the lack of an automatic geometric-curvature bridge.

## Verification and scope

`checks/raf_colimit_viability_pass18.py` checks the finite RAF memberships, steady values and threshold comparison and illustrates the positive sequence approaching zero; output: `raf_colimit_viability_checks_pass18.txt`. The previous coend-colimit finite check was rerun: 1,024 cocones factor uniquely in its example, including non-adapter mediators and the empty-carrier caveat. This is not a substitute for the categorical proof or a test of arbitrary residual-dependent diagrams.

Structural checks retain all 37 historical anchors with no missing/duplicate local labels or absent figures. The main manuscript rebuilt in two final LaTeX passes (95 pages), with the unchanged supplement at 15 pages. No searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings appeared.

Whether an application-specific viability functional is monotone, continuous on a directed system, positive, or related to kappa remains to be established. The broader manuscript merit audit remains unfinished.
