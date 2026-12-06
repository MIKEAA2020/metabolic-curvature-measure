# Boundary-aware solver: a second rigorous bridge and short-horizon test

**Date:** 1 December 2026. This supplements `PROJECTED_DYNAMICS_BRIDGE.md` and `PROJECTED_MODEL_NUMERICAL_FOLLOWUP.md`. No manuscript or deposited source was changed.

## 1. A penalty system with a rigorous projected limit

Let `C=[0,B]^d`, `P=P_C`, and let `f:C→R^d` be L-Lipschitz and bounded in Euclidean norm by M. Starting from `yε(0)=x₀∈C`, solve the globally defined ODE

```
yε′ = f(P yε) − (yε−P yε)/ε,       ε>0.                    (Rε)
```

The second term penalizes distance outside the box; the reaction field is evaluated at the projected point. This is not the original unbounded ODE and does not force yε exactly inside the box at finite ε. Nevertheless, it provides a second rigorous bridge to the projected solution `x`, which satisfies `x′+n=f(x)`, `n∈N_C(x)`.

**Proposition.** On each finite interval `[0,T]`, `P yε` converges uniformly to `x` as ε→0. More explicitly,

```
dist(yε(t), C) ≤ ε M,
||P yε(t) − x(t)||²
  ≤ (2M²ε + L²M²ε²) [exp((2L+1)t)−1]/(2L+1).             (2)
```

**Proof.** Set `w=yε−P yε`. It belongs to `N_C(P yε)`. Differentiating the squared distance to C and using `||f||≤M` gives, in the usual almost-everywhere sense, `d dist(yε,C)/dt ≤ M−dist(yε,C)/ε`. Since the initial distance is zero, `||w||≤εM`.

Let `e=yε−x` and choose `n=f(x)−x′∈N_C(x)`. For the projected solution, `||n||≤M`. Because `w∈N_C(P yε)` and `x∈C`, `w·(P yε−x)≥0`; because `n∈N_C(x)` and `P yε∈C`, `n·(P yε−x)≤0`. Thus

```
(1/2) d||e||²/dt
 = e·[f(P yε)−f(x)] − e·w/ε + e·n
 ≤ L||e||² + L||w||||e|| + M||w||
 ≤ (L+1/2)||e||² + (L²M²ε²)/2 + M²ε.
```

Apply Grönwall, then use `||P yε−x||≤||yε−x||` by nonexpansiveness of projection. The estimate is deliberately conservative. For each fixed ε the right side of (Rε) is globally Lipschitz, since projection is nonexpansive and f is Lipschitz on C, so the ODE is well-defined. The existence and uniqueness of the projected solution are as stated in the earlier bridge note.

Together with the clipped-Euler convergence theorem, this establishes that the two approximation families have the **same** finite-horizon projected limit, without identifying either finite discretization with the limit.

## 2. Independent numerical test to t=5

`relaxed_projected_check.py` constructs a separate stoichiometric rate field from the archived reaction specifications, runs (Rε) with implicit BDF at ε=0.01, 0.001, 0.0001, and compares Radau at ε=0.0001. It samples 501 points on `[0,5]`. Four random interior-point finite-difference checks against a tiny original Euler step give maximum absolute derivative discrepancies below 3.51×10⁻⁷ for each network; the earlier report also checked the default initial state. These checks support, but do not prove, complete transcription equivalence.

| Network | max endpoint difference: ε=.001 vs .0001, BDF | max endpoint difference: Radau vs BDF at ε=.0001 | largest sampled box violation of yε at ε=.0001 |
|---|---:|---:|---:|
| H | 0.00000267 | 0.00000101 | 0.0053121 |
| I | 0.00000160 | 0.000000724 | 0.0054636 |
| J | 0.0000172 | 0.0000118 | 0.0059682 |

The differences are maximum absolute coordinate differences between **projected endpoints** `P yε(5)`. All integrations reported success. These are numerical cross-checks, not rigorous a posteriori error bounds. The violation figures are maxima over sampled output points, not proven continuous-time maxima; the theorem instead gives the general `εM` bound.

At ε=.0001 using BDF, projected endpoint values `(GLU, PYR, AcCoA, ASP)` are approximately H `(100,100,7.59632,0.03727)`, I `(100,100,7.19755,0.04007)`, and J `(100,100,6.54671,0.02562)`. These are short-time diagnostic values; they are not steady-state claims or causal verdicts.

## 3. Independent-family agreement at the same horizon

`short_euler_compare.py` uses the original source's clipped Euler update, changing only dt and trajectory-memory retention, and compares its t=5 endpoint to the projected ε=.0001 BDF result:

| Network | h=.0003125 | h=.0001 | h=.00005 |
|---|---:|---:|---:|
| H | 0.0029133 | 0.0009318 | 0.0004656 |
| I | 0.0027317 | 0.0008739 | 0.0004368 |
| J | 0.0123642 | 0.0039647 | 0.0019881 |

Entries are maximum absolute differences over all species. The observed reduction is consistent with convergence of the two schemes toward a common short-horizon solution, and is a meaningful cross-implementation check; it is not a certified error bound for either method. These tests extend beyond the first cap contact of the unclipped ODE, around t=3.1–3.5, so they are not merely comparisons in the unconstrained interior. They do not resolve the much longer t=25 endpoint sensitivity reported previously.

## 4. Assessment and next dependency

This route is now supported by **both a general convergence argument and short-horizon numerical agreement**. It is promising for establishing the limiting constrained dynamics, but it still does not validate the original h=.05 run, the biological interpretation of clipping, or the Phase I/III causal claims.

Next: extend the penalty and Euler comparison incrementally beyond t=5, examine tolerance/ε convergence, and record active constraints and integrated normal reactions. If a stable long-horizon state is found, test the projected equilibrium/complementarity residual and quantify dependence on the cap and initial conditions. A boundary-supported state requires an explicit physical account of its constraint force before it can support a self-maintenance claim.

## Reproduce

From this directory:

```
OPENBLAS_NUM_THREADS=1 python3 relaxed_projected_check.py
OPENBLAS_NUM_THREADS=1 python3 short_euler_compare.py
```

Outputs are `relaxed_projected_check_output.txt`, `relaxed_projected_states.json`, and `short_euler_compare_output.txt`. Earlier ODE construction is in `independent_ode_check.py`. Re-running both tests is computationally nontrivial.
