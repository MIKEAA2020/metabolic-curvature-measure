# G — pathwise viability integration + Set-functor lift (v51 pass 1)

## 1. All-branch pathwise viability integrated into a curvature statistic

`pathwise_viability_bridge.tex` adds a loop-viability statistic for a
finite smooth margin family:

```
V_eps = max{ (4 M eps + L W)/h0,
             kappa(x0) * area_eps + C' eps^3 + L W/h0 } .
```

If `V_eps < 1`, the minimum margin is positive at every point of the
lifted square and the endpoint bound is positive. The first term is
the independent all-branch pathwise bound (every margin is controlled
at every intermediate point); the second is the active-branch
curvature/endpoint bound. The result generalizes the selected
finite-envelope construction in the illustrative supplement to a
finite family of smooth margins, with ties handled by the active set
`A = {j : H_j(x0) = h0}`.

The flat-connection counterexample in `rem:smallloop-scope` shows the
pathwise term cannot be removed: curvature can vanish and endpoint
loss can be zero while an intermediate margin is negative. The
statistic is therefore a single scalar, but not curvature alone.

## 2. Set-functor lift of the maximal RAF

The naive object-level extension

```
F_0(X) = (X \ U) union D(X cap U)
```

is **not** a Set endofunctor: with `U = {a,c}`, `D(S) = S cap {a}`,
`X = {b}`, `Y = U`, `f(b) = c`, we get `F_0(X) = {b}` but
`F_0(Y) = {a}`, so `f(F_0(X))` is not contained in `F_0(Y)`. The proof
is in the bridge file.

Two further clarifying results are recorded:

- Extending `D` on subsets and inclusions is not enough: the identity
  functor extends `D = id` on `2^{a}`, but its terminal coalgebra is
  the singleton, not `R_max = {a}`.
- The constant functor at `R_max` has the right terminal coalgebra but
  does not extend the iteration.

A sufficient condition is stated: any `omega^op`-continuous Set
endofunctor whose terminal sequence `F^n(1)` is isomorphic to the
deflationary iteration `D^n(U)` has terminal coalgebra `R_max`. This
pinpoints the missing construction and avoids claiming a nontrivial
lift that has not been built.

## Status

- Pathwise integration: proved in the bridge file (pending integration
  into the next manuscript version and independent proof review).
- Set-functor lift: obstruction and sufficient condition proved; the
  genuine lift remains open.
- The final item in G, a curvature statistic with **no** independent
  pathwise bound, is impossible in general by the flat-connection
  counterexample; the bridge states the precise replacement.
