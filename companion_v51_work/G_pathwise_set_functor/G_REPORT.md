# G — pathwise viability integration + Set-functor lift (v51, independently refined)

## 1. Pathwise and endpoint viability

`pathwise_viability_bridge.tex` states a finite-margin result with two
separate controls:

- a first-order pathwise bound from the horizontal derivatives along
  all four edges plus the auxiliary-state variation; and
- a second-order endpoint bound from the active-margin curvature term,
  with an independently bounded auxiliary return segment.

The corrected bridge writes the endpoint expansion at fixed auxiliary
state `z0` explicitly, then subtracts `L W_epsilon` to reach the actual
endpoint. It also separates horizontal-lift notation from margin
indices, uses the manuscript's `\kk` notation, and restricts the
active-set argument to sufficiently small loops. If the displayed
maximum `V_epsilon` is below one under all stated hypotheses, the
minimum margin is positive along the lifted square and at the returned
endpoint. This is not curvature alone and is not an invariance or
viability-kernel theorem.

The flat-connection example in `rem:smallloop-scope` remains a valid
warning against dropping the pathwise term: zero curvature and zero
leading endpoint loss do not by themselves preclude an intermediate
negative margin.

## 2. Set-functor results

The naive object-level lift remains refuted by the explicit map
counterexample in the bridge.

Two errors in the first-pass statements have been corrected:

1. The original `U={a}` / `D=id` example did **not** refute the
   identity-functor lift: its terminal coalgebra `1` is isomorphic to
   the singleton `R_max={a}`. The counterexample now uses
   `U={a,b}`, so `R_max` has two elements and cannot be isomorphic to
   the terminal coalgebra of `Id`.
2. Matching `F^n(1)` with `D^n(U)` “for all n” included `n=0` and
   would require `1\cong U`. The sufficient condition is now stated
   for `n\ge1`; the terminal-sequence component at `1` is uniquely
   determined and adds no inverse-limit data. Finiteness of `U` is
   explicit, matching Theorem `thm:maxraf-terminal`.

These repairs preserve the intended conclusion: a genuine lift must
realize the deflationary iteration in a functorial terminal sequence;
no such endofunctor is constructed here.

## Verification status

The LaTeX bridge has not been compiled in this workspace because no
TeX engine is installed. The mathematical edits are source-reviewed;
they remain subject to an actual manuscript build and independent
proof review before integration into a release.
