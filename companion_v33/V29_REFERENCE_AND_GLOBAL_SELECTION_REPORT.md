# v29: reference sensitivity and a global selection outer relaxation

## Constructive advance

For an L1 two-stage problem, a proposition encloses **every** second-stage optimizer over **every** first-stage optimizer in a convex, LP-computable outer set. For any feasible first-stage anchor a0, the second-stage output y satisfies

`||y-a0|| ≤ dist(a0,C2) + 4 ||a0||`.

If `||x-a0|| ≤ D` is independently certified for every first-stage optimizer, the sharper bound is `dist(a0,C2)+2D`. The proof uses the first-stage optimum and the 1-Lipschitz property of distance to a set. For a polyhedral second-stage set and an affine readout, two LPs bound all possible second-stage readouts; opposite endpoints give an outer interval for two protocol orders. If that interval excludes zero, a correct exact/certified implementation proves the sign. Inclusion of zero is inconclusive because the relaxation admits non-sequential states. Release steps need separate set-nesting checks.

A small numerical toy samples 50 tied first-stage choices and checks the inclusion with a feasible, deliberately nonoptimal anchor. This is a consistency check, not proof of the general theorem.

## Global selection result: inconclusive, explicitly

Applying the loose outer relaxation to the tolerance-classified iML tangent model gives numerical forward-minus-reverse biomass coefficient intervals approximately:

- sdhD–nuoG: **[−1.270, +4.466]**.
- zwf–gnd: **[−1.018, +1.018]**.

Both contain zero. These are *outer* intervals, not evidence that either endpoint or either sign is achievable. They are wide enough that the inexpensive bound cannot establish selector-independent signs. Results are numerical and do not constitute exact LP certificates. See `tangent_bridge/global_outer_face_bound.py` and its JSON/output. This explicitly prevents interpreting v28's seven first-stage samples as a global robustness guarantee.

## Reference and active-set sensitivity

- The original archived WT remains unchanged. L1-projecting it onto the original bounds and steady-state constraints gives a 2.88e-14 L1 change and a 3.84e-13 mass residual—the same reported residual as the input. This is numerically very close; it is **not** an exactly certified mass-balanced reference.
- A separate *illustrative sensitivity scenario* forces GCALDD, MALS and PPPGO3 to zero while minimizing L1 change. It differs from the archived reference by 0.002538 in L1, shifts biomass by −7.33e-6, and has a mass residual of 1.83e-10. It is not the recovered historical state or a biologically preferable reference. Neither scenario has an exact arithmetic certificate.
- With the archived reference, the selected tangent biomass coefficients for both pairs reproduce v27 at active-bound tolerances 0, 1e-10 and 1e-8; at 1e-6 they are approximately +0.001579 and −0.012306. The LPs were infeasible at the tested 1e-4 and 1e-3 classifications. Treating a merely nearby bound as active changes the problem.
- With the zero-forced sensitivity reference, the selected biomass differences are approximately zero for both pairs at 0, 1e-10 and 1e-8 classification, while the corresponding L1 vector order differences are nonzero. At 1e-6, the second pair gives approximately −0.014518. These are selected LP solutions, not global selection extrema. Reference and active-set choices can substantially alter the selected response; these experiments do not assign a unique cause to the change.

`tangent_bridge/reference_and_activity_sensitivity.py` records all 36 reference/tolerance/pair trials, errors, per-stage residuals and three reference vectors. The forced-zero reference changes the vector used in the WT-relative intervention-bound model as well as the selected base state; it is a combined sensitivity experiment, not an isolated causal attribution.

## Build and preservation

The 144-page v29 main PDF built using pdflatex, BibTeX and two further pdflatex passes. The final log has no detected undefined reference/citation, multiply-defined label, overfull box or oversized float warning. Source scan found 431 labels, zero duplicates and no missing standard references. Hyperref PDF-string warnings remain. Scripts, pinned inputs and results are included. No biological experiments were performed; numerical diagnostics and typesetting are not independent proof review. V21/v22 and v28 manuscript versions remain unchanged.

## Next

Improve the outer bound by obtaining a useful certified radius D over the first optimal face, or use a carefully bounded global complementarity/bilevel optimization formulation; an unjustified finite big-M would invalidate a purported certificate. Establish an actually exact or rigorously bounded reference/active set, and separate base-state perturbation from intervention-bound changes. Only after these issues are resolved should any selected sign be promoted to a model-independent geometric conclusion.
