# Validated local stability of the H/I/J projected equilibria

**Date:** 1 December 2026. This builds on `INTERVAL_EQUILIBRIUM_CERTIFICATE.md`. It concerns the continuous projected system on `[0,100]^d`, not the historical `h=0.05` Euler map. No manuscript or deposited repository source was changed.

## Result

Under the same explicit computational assumptions as the equilibrium certificate, each of the three certified projected equilibria is **locally exponentially stable for the full projected dynamics**, including perturbations off its active upper-boundary face. This is a local result: no basin size, global attraction, uniqueness outside the certified face box, or biological viability is asserted.

The proof combines (i) interval-certified equilibrium and strictly positive outward rates at the active upper faces, (ii) a validated quadratic Lyapunov inequality on the free-coordinate dynamics of the active face, and (iii) a finite-time face-entry argument for nearby off-face states.

## 1. Validated Lyapunov inequalities on the active faces

Let `g(u)` denote the free-coordinate dynamics with the certified upper-active coordinates fixed to 100; let `u*` be its certified root. For each network, the program computes a symmetric floating-point matrix `P` by solving an approximate continuous Lyapunov equation at the candidate center. It then represents every entry of P as an exact binary-valued point interval and uses outward interval arithmetic to verify, **throughout the root box X**,

```
P ≻ 0,             −[J_g(u)ᵀ P + P J_g(u)] ≻ 0.
```

The verification uses interval LDLᵀ elimination with strictly positive pivots. The interval Jacobian analytically encloses the derivatives of the independently assembled reaction field throughout X. The table gives conservative lower summaries of the resulting interval pivot lower endpoints; these are **LDL pivots, not eigenvalue bounds**.

| Network | Free dimension | Lower bound for all P LDL pivots | Lower bound for all negative-Lyapunov-matrix LDL pivots |
|---|---:|---:|---:|
| H | 45 | >1.76×10⁻⁵ | >0.973 |
| I | 47 | >2.04×10⁻⁵ | >0.969 |
| J | 33 | >1.20×10⁻⁵ | >0.992 |

The symmetric exact real matrix `−(JᵀP+PJ)` is enclosed entrywise by the interval construction. For any particular `u∈X`, successful interval LDL elimination guarantees its exact LDL pivots are positive; hence that real symmetric matrix is positive definite. The same applies to P. The result is conditional on correct directed rounding by `mpmath.iv`, faithful implementation of the deposited rate expressions, and the source data and code being as recorded; this is a reproducible computer-assisted proof, not proof-assistant formalization.

On a sufficiently small convex neighborhood of u* contained in X, write `e=u−u*`. The mean-value identity and the verified matrix inequality give

```
d(eᵀPe)/dt = ∫₀¹ eᵀ[J_g(u*+s e)ᵀP + P J_g(u*+s e)]e ds < 0
```

for `e≠0`. Compactness of a smaller closed neighborhood upgrades strict negativity to a uniform quadratic bound. Together with `P≻0`, this proves local exponential stability of u* **within the active face**. The certificate provides the inequality, not an optimized convergence rate.

## 2. Perturbations off the active face

At the certified equilibrium every upper-active coordinate has `f_i>0`, with interval lower bounds exceeding 5.0005, 4.9999 and 4.9965 for H, I and J. All other coordinates are strictly interior. By continuity there is a full-state neighborhood in C in which each such active coordinate has `f_i≥c>0` and every free coordinate remains away from both faces.

For a projected trajectory in that neighborhood, each upper-active coordinate below 100 increases at rate at least c until it reaches 100; once there it remains at 100 while the trajectory stays in the neighborhood. Given an arbitrarily short fixed time window, choose the initial state sufficiently close to the equilibrium: Lipschitz continuous dependence of projected solutions on initial data keeps the trajectory in the neighborhood over that window, and each active coordinate starts close enough to 100 to reach its face within it. At that point all active coordinates are fixed and the free coordinates are close enough to lie in the invariant local Lyapunov sublevel set from §1. Face stability then keeps the trajectory in the neighborhood and drives it exponentially to the equilibrium.

This proves local asymptotic stability in the entire box. The finite-time continuous-dependence bound plus the exponential decay on the face yields local exponential stability after adjusting the multiplicative constant to cover the bounded initial transient. No explicit radius or quantitative decay rate is claimed.

## 3. Scope and interpretation

- These equilibria are supported by **strictly positive boundary normal forces**; they are not equilibria of the unclipped rate ODE. The cap remains a mathematical modeling assumption whose physical meaning is unresolved.
- As interval-certified earlier, 7, 7 and 9 nonfood coordinates, respectively, are below 0.1. Thus local stability does not make the points viable under an all-nonfood-at-least-0.1 definition.
- Continuous-time local stability does not imply stability or accuracy of the coarse historical clipped Euler step. It does not validate the Phase I or Phase III causal protocols or identify another viable equilibrium.
- The statement relies on the rate law formed from the Python source's floating-point constants interpreted as exact real binary values, not on an interval simulation of every floating-point instruction in the deposited numerical loop.

## Reproduction

From this directory:

```
OPENBLAS_NUM_THREADS=1 python3 interval_stability_certificate.py
```

The script executes the interval root/strict-complementarity certificate and then the interval Lyapunov checks. Full logs are in `interval_stability_certificate_output.txt`. Inputs include `late_equilibrium_candidates.json`, pinned source data in `artifacts/`, and `interval_equilibrium_certificate.py`; NumPy, SciPy and mpmath are required.
