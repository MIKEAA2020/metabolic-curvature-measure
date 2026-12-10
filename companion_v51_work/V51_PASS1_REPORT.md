# Companion v51 — Pass 1 report

## Scope

This pass executes the feasibility-first topological order proposed for
the eight remaining conjectural/externally dependent items:

```
D (handoff data) -> E (selector uniqueness/stability) -> G (Set-functor
+ pathwise viability) -> A (WCIG + semantic interfaces) -> C (biological
kinetics) -> H (all-times viability) -> B (noncartesian feedback +
semantic fixed point) -> F (independent biological validation).
```

Pass 1 produced concrete results for D, E, G, and A. C, H, B, and F
remain for later passes; their dependencies and the required external
inputs are recorded below. No manuscript version was overwritten and
no commit/push was made in this pass.

## D — exact finite-depth handoff audit (completed for stored histories)

**Artifacts:** `companion_v51_work/finite_depth_handoff/`

- Declared exact tangent problem: rational-WT base point (exact
  `S x0 = 0`), affine stage bounds scaled from `x0`, independent AST
  GPR semantics, stored tangent vectors interpreted as exact binary
  rationals.
- Computed exact tangent-box feasibility, exact mass residuals, and the
  path-specific bound-lift radius `eps_*` of
  `prop:finite-tangent-lift-v28` for all four stored histories.

| pair / order | exact eps_* | bound lift to 1/8 | exact tangent feasible? |
|---|---|---|---|
| sdhD--nuoG forward | 0 | no | no (active-row violation ~1.86e-17) |
| sdhD--nuoG reverse | 0 | no | no (same artifact) |
| zwf--gnd forward | 0.014977475084860178 | no | no |
| zwf--gnd reverse | 0.1836787337254617 | yes, bounds only | no (nonzero mass residual) |

- The `zwf--gnd` radii reproduce the manuscript's numerical crossings
  (~0.0150, ~0.184); the `sdhD--nuoG` nonzero stage crossings
  (~9.83e-05 at PPPGO3, ~1.18e-05 at MALS) also match.
- **Conclusion:** no stored historical tangent history is an exact
  handoff at 1/8. Three fail the bound lift; the fourth passes only
  the bound test and has nonzero exact mass residual. This does not
  rule out other exact tangent histories; it requires exact
  re-optimization/repair. The pinned `zwf--gnd` finite-depth sign is
  already independently covered by the direct v48/v49 certificates.

**Next D pass:** exact rational reconstruction of tangent L1
optimizers (or exact repairs) per stage, with independently checked
KKT duals, using the existing `selector_gap_work` machinery.

## E — selector uniqueness and tolerance stability (pass 1 complete)

**Artifacts:** `companion_v51_work/selector_uniqueness/`

- Numerical (non-exact) screen of the deposited 3-stage lexicographic
  pFBA selector on all 1,516 single-gene KOs plus WT (1,517
  instances), reimplemented from `iML1515.json` with HiGHS and an
  independent AST GPR evaluator.
- Optimal-face test: optimize two fresh generic functionals over
  `{w.v = w.v0}` in the stage-3 polyhedron; a different flux optimum
  is a direct non-uniqueness witness.
- **Result: 1,517 / 1,517 numerically stage-3 unique** at the declared
  base tolerances, 0 non-unique, 0 errors. The b0116 face LP failed
  under default HiGHS; 12/12 scaled/unscaled method/presolve retries
  succeeded with L1 changes < 4.4e-9, so it is also unique.
- 1,065 genes have a sole-KO GPR effect; the other 451 coincide with
  WT.
- Tolerance sensitivity (not exact stability): max L1 change is
  4.55e-4 at 10x, 5.00e-3 at 100x, and 5.04e-2 at 1000x tolerances
  (all maxima at b0116). The screen does not establish exact tolerance
  stability.

**Next E pass:** exact stage objectives and the exact face/edge
uniqueness criterion for selected instances, starting with the pinned
`zwf--gnd` case and a representative KO panel.

## G — pathwise integration + Set-functor lift (pass 1 complete)

**Artifacts:** `companion_v51_work/G_pathwise_set_functor/`

1. **Pathwise integration (proved).** New bridge
   `pathwise_viability_bridge.tex` defines the loop statistic
   ```
   V_eps = max{ (4 M eps + L W)/h0,
                kappa(x0) area_eps + C' eps^3 + L W/h0 }
   ```
   and proves that `V_eps < 1` implies positivity of the minimum of a
   finite smooth margin family at every intermediate point of the
   lifted square and at the endpoint. The first term is the
   independent all-branch pathwise bound; the second is the
   active-branch curvature/endpoint bound. Ties are handled by the
   active set. The flat-connection counterexample shows the pathwise
   term cannot be removed. Compiles standalone (3 pages).
2. **Set-functor lift (obstruction + sufficient condition).** The
   naive lift `F_0(X) = (X\U) union D(X cap U)` is proved not
   functorial. Extending `D` on objects and inclusions is shown
   insufficient (identity functor for `D = id`). The constant lift is
   trivial and does not extend the iteration. A sufficient condition
   is proved: any `omega^op`-continuous Set endofunctor whose terminal
   sequence `F^n(1)` reproduces `D^n(U)` has terminal coalgebra
   `R_max`. The genuine lift remains open.

## A — WCIG update and semantic interfaces (pass 1 complete)

**Artifacts:** `companion_v51_work/A_wcig_interfaces/`

- `wcig_candidate_bridge.tex` defines a concrete forward
  worldview-constrained information-gain update
  ```
  Phi_W(q, ell) = argmin_{r in W} { KL(r||q) - sum_y r_y ell_y }
  ```
  on the fixed-sector BA prior manifold.
- Proved: existence/uniqueness; sector-wise Gibbs/Bayes posterior when
  `W` is the full prior manifold; I-projection when `ell = 0`;
  exponential-tilt form for affine worldviews, linking the update to
  the Fisher metric through the log-partition Hessian.
- Explicitly not supplied: typed residual object, backward decoder,
  compatibility `A_6 = M_7`, and the other six semantic interfaces.
  The BA posterior decoder becomes a candidate only after identifying
  the WCIG output with the BA output prior and supplying the channel
  and source law. Compiles standalone (2 pages).

## C — concrete biological kinetic realizations (scoped)

The existing kinetic realization (`thm:kinetic-simplex-lift-v24`)
is explicitly an engineered controlled-exchange network, not a
biological kinetic model. A concrete biological realization requires
external data not present in the repository:

- a declared kinetic law and parameter set (rate constants, `k_cat`,
  `K_m`, enzyme/catalyst concentrations) for the maintenance network;
- a food/input law and thresholds;
- the dynamic-realization equalities `v(x*) = v*`,
  `N v* - D x* + u_food = 0` with `x* > 0` and essential thresholds;
- a specified knockout/restoration protocol.

No biological parameters were fabricated. This item remains
externally blocked until such a model is supplied.

## H, B, F (later passes)

- **H (all-times viability):** the v49 certificate is final-time only.
  A conditional all-times extension is feasible: if a uniform
  reference biomass margin is available on the selector-class
  reference paths, the same convolution recursion bounds the tracking
  error at all times after stage 2, and a large enough `K` preserves
  viability. The current v48/v49 JSON does not record leaf-wise
  biomass bounds, so this hypothesis must be checked before claiming
  it for the full pinned class.
- **B (noncartesian feedback + semantic fixed point):** depends on A;
  the WCIG forward map is a candidate component, but the typed
  interfaces and comparison remain open.
- **F (independent biological validation):** depends on C and, for
  broad claims, E/B; requires preregistered common-domain comparison
  and independent interventions. No new biological experiments were
  performed.

## Tool reliability notes

The intermittent `Organization permission policy is unavailable`
error affected bash, read/grep, write, edit, and todowrite at various
points. Workarounds used successfully:

- retry after short waits (5-15 s);
- use the read/grep tools when bash was blocked, and vice versa;
- use `background_process` for long jobs and inspect logs later;
- use `git cat-file blob <sha>` when the partial clone's promisor fetch
  failed (DNS blocked);
- install missing Python packages into a `--target` directory and use
  `PYTHONPATH` when the system Python lacked them;
- keep all long-running results in files so retries are idempotent.
