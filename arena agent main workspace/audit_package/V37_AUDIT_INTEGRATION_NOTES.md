# v37 audit-integration notes

This is a new working version. It does not overwrite
`journal_manuscript_v37_audit_implemented.tex` or any earlier PDF.
The new source is `journal_manuscript_v37_audit_integrated.tex`.

## Surviving audit points and disposition

1. **Boundary matching was treated as an independent hypothesis.**
   Within the paper's fixed-matrix lexicographic class, uniqueness already
   implies Lipschitz continuity by Hoffman's lemma. Added
   Corollary `cor:lex-lipschitz-v37int`; updated the introduction, Methods,
   Assumption `ass:lex`, and technical proof. Boundary matching is now
   automatic where uniqueness is verified and remains an external hypothesis
   only outside that class. The `max θx` counterexample is retained as an
   outside-class warning. The induction now states explicitly that the
   cellwise affine value pieces agree on cell boundaries by the same
   Hoffman/Lipschitz continuity.

2. **The genericity condition was stated on the split variable `x`, while
   the selected statistic uses only `v`.**
   Restated the condition on the projected polytope `Q = πP`: require
   `wᵀd ≠ 0` for every nonzero edge direction of `Q`. The Methods section
   now notes explicitly that when the stage-3 budget is slack,
   `(0,t,t)` preserves `v` and increases `f+r`; when the budget is active
   those auxiliary directions are absent. In either case only projected
   flux directions matter.

3. **Quadratic exactness of the cell reconstruction was asserted from
   scaling homogeneity alone.**
   Homogeneity only gives `S_C(q_H)=hᵖL_P(H)` for a linear map. The proof now
   establishes `L_P=I` for translation-invariant periodic complexes using
   the periodic gradient error and boundary-flux cancellation. Single-orbit
   and multi-orbit (period-block) cases are separated; the right-triangle
   atom calculation is retained as a direct check. Boundary cells contribute
   only `O(h)` to the `L¹` error.

4. **The flat-norm/KR proof passed from smooth to bounded-Lipschitz tests
   without an explicit density or mass-bound argument.**
   The proof now states the `C_c^0` extension and the uniform mass bound,
   and the theorem scopes the flat norm to compactly supported tests.
   The standing shape-regularity hypothesis is used; quasi-uniformity is no
   longer asserted as necessary.

5. **The dual vertex argument ignored lineality from dependent
   stoichiometric rows.**
   The proof now quotients the free dual variables by `ker Sᵀ`, notes that
   lineality has zero objective cost, and applies the max rule to the pointed
   quotient. The dual-face statement is restricted to interior parameter
   points; a boundary normal-cone term is recorded.

6. **The one-dimensional total-variation extension was advertised only
   through a `C²` argument.**
   Added the direct concave piecewise-affine P1 argument: secant slopes are
   nonincreasing and total variation telescopes. The vector-valued flux and
   path-score cases remain outside the claim.

7. **The mean-W1 Glivenko–Cantelli constant omitted `√(2/π)`.**
   Corrected
   `C = √(2/π)∫√{F(1−F)} dx`.
   The gene-panel population constant changes from `2.49` to `1.99`; the
   old 2.5%/8.2% cut-panel match figures used the unnormalized constant and
   are explicitly superseded. The cut panel is also noted to be dependent
   within cuts, so the iid prediction is heuristic there.

8. **The sec-law proposition silently used planar formulas in a general-p
   appendix.**
   The proposition is now explicitly planar (`p=2`) with Gaussian curvature.
   A sentence records the higher-dimensional `(p+1)/2` Gauss–Kronecker
   normalization without claiming its weak convergence.

9. **Monge–Ampère notation conflated gradients and normals and called
   p=2 edges “facets.”**
   Renamed incident gradients `g_i`, jumps `j_i`; changed “three facets meet”
   to “three affine cells meet along three facets,” added the `p+1`-cell
   hypothesis for the simplex formula, and clarified that
   `det D²f({v})` denotes the Monge–Ampère atom, not a Hessian determinant.

10. **Path decomposition ignored one-sided boundary stencils.**
    The identity is now stated for events in the open interval
    `(t_1,t_{N−1})`; first/last interval events require separate endpoint
    accounting.

11. **Mollifier smoothness did not support the displayed `D²φ` estimates.**
    Stated `φ ∈ C_c²` in the resolution theorem and both corollaries.

12. **“Finite” Hessian measures were claimed without a compact domain.**
    Changed the value-layer and dual-face wording to locally finite, finite
    on compact subsets.

13. **Build blockers in this environment.**
    Removed unused `mathrsfs` (no `\mathscr` uses; `rsfs10.tfm` absent) and
    disabled microtype font expansion (non-scalable font error). These are
    build-only edits in the new version.

14. **Additional precision.**
    The TV counterexample now specifies the `(1,−1)` diagonal and the edge
    count; the remark explains why a 2D convex data function can still have
    signed diagonal atoms, while the one-dimensional slope argument is
    special.

## Verification performed

- `pdflatex` × 3: 49-page PDF, no unresolved references, citations, or
  duplicate labels.
- `python3 verify_v37_integrated_structure.py`: all 32 structural and
  provenance checks pass.
- `python3 verify_v37_audit_integration.py`: static checks and exact rational
  checks pass. Exact TV ratios: `383/128 = 2.9921875` and
  `891/640 = 1.3921875`. Corrected mean-W1 constant:
  `0.3133285343288751`.

## Residual caveats

- The 16-triangle primal–dual certificate and the historical 372-check suite
  were not rerun. Their scoped claims remain as before.
- The deposited `e32_event_measure_stabilization.png` image has been replotted
  with the corrected GC normalization (the `sqrt(2/pi)` factor). The measured,
  null, split-half, and trajectory curves are unchanged; they were read back
  from the deposited JSON and re-rendered under matplotlib 3.9.2 (the version
  that produced the original), matching the original rendering outside the two
  iid/BGU guide lines. The script's `gc_constant_1d` now carries the factor, and
  the JSON/CSV guides and both deposited PNGs are updated. The full E32
  experiment was not re-executed because the raw M4/M1M3/E24 inputs and the
  cobra engine are not present in this environment.
- The v37 abstract is 264 words by the release checker, above the 250-word
  journal cap recorded in the preamble. This is pre-existing and was not
  rewritten here to avoid unrequested claim loss.
- The empirical numbers and their artifact crosswalk were not independently
  re-derived.
