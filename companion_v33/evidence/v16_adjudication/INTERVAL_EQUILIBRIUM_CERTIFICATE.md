# Interval-certified projected equilibria for H/I/J

**Date:** 1 December 2026. This advances `PROJECTED_EQUILIBRIUM_SEARCH.md` from floating-point candidates to conditional computer-assisted certificates. It does not modify the manuscript or validate the biology.

## 1. Result

For each of the three deposited networks, the interval computation certifies a **unique free-coordinate root in the specified tiny box on the specified active face**. Every upper-face rate is strictly outward throughout that box. Therefore, on the stated mathematical interpretation of the source constants and reaction field, each box contains an actual equilibrium of the continuous projected system on `[0,100]^d`.

The certified equilibria have nonfood coordinates strictly below 0.1: seven in H, seven in I, and nine in J. Hence these particular equilibria cannot satisfy an all-nonfood-at-least-0.1 viability condition. This does not exclude other equilibria, other viability definitions, or other choices of concentration cap.

| Network | Free coordinates | Center radius used | Upper bound for interval contraction row sum | Guaranteed lower bound on every active upper-face rate | Certified nonfood coordinates below 0.1 |
|---|---:|---:|---:|---:|---:|
| H | 45 | ≈10⁻⁸ | <0.0755 | >5.0005 | 7 |
| I | 47 | ≈10⁻⁸ | <0.0782 | >4.9999 | 7 |
| J | 33 | ≈10⁻⁸ | <0.0209 | >4.9965 | 9 |

The radius column is nominal: endpoints are the actual binary floating-point results of `center ± 1e−8`, represented exactly in the interval computation. Every free interval lies strictly inside `(0,100)`. Active upper coordinates are fixed at exactly 100; there are no active lower coordinates in these certificates.

The centers and active sets are in `late_equilibrium_candidates.json`; output and complete code are `interval_equilibrium_certificate_output.txt` and `interval_equilibrium_certificate.py`. The seven/nine species are named in the output and the preceding search report.

## 2. Certificate construction

Write `u` for the coordinates not fixed at 100, and `g(u)` for their entries of the independently assembled rate field with all active upper coordinates fixed. Let `X` be the box around the numerical center `u₀` and let `Y` be an approximate inverse of the midpoint Jacobian. The script uses 40-decimal-place `mpmath.iv` outward interval arithmetic to enclose `g(u₀)`, `J_g(X)`, and

```
K(X) = u₀ − Y g(u₀) + (I − Y J_g(X))(X−u₀).
```

It directly verifies:

1. `K(X)` is strictly contained in `X` coordinate by coordinate.
2. The infinity-norm bound `sup_{J∈J_g(X)} ||I−YJ||∞ < 1` holds, using interval row-sum bounds.
3. Each free-coordinate interval remains strictly in the box interior, each active upper-face component has `f_i>0` throughout `X`, and the reported sub-threshold coordinates have interval upper endpoint strictly below 0.1.

For the map `T(u)=u−Yg(u)`, the interval mean-value enclosure gives `T(X)⊆K(X)⊂X`, and the row-sum check makes T a contraction on X. Banach's theorem gives a unique fixed point in X. The same norm bound implies `YJ_g(u₀)` and hence square `Y` are nonsingular, so a fixed point satisfies `g(u)=0`. Strict upper-face signs provide the remaining normal-cone complementarity conditions. Thus the root is a projected equilibrium. Uniqueness here is **only within the certified active-face box**, not a global uniqueness claim.

The interval computation independently evaluates both the rates and their Jacobian analytically, using the reaction list as data. The script treats each Python floating-point model parameter as its exact binary value and evaluates the corresponding real rate expressions with interval arithmetic; it does **not** certify every intermediate rounding of the source program's ordinary floating-point Euler loop. In the certified boxes all concentrations are strictly positive, so the source's substrate/catalyst zero guards do not introduce a branch ambiguity there. The conclusion is conditional on the source data transcription, the interval library's correct outward rounding, and the usual correctness of the code and runtime. It is not a formal proof-assistant verification.

## 3. What this resolves—and what it does not

This establishes, in a reproducible computer-assisted sense, the **existence of boundary-supported equilibria** for the continuous projected models, with rigorous local root isolation on each fixed active face and strict complementarity. It substantially strengthens the earlier floating-point candidates.

It does **not** prove attraction or stability, global uniqueness, existence or nonexistence of another viable equilibrium, or equivalence to the deposited `h=0.05` discrete map. The previous finite-difference free-face eigenvalues are only stability evidence. A full stability result would require a verified Jacobian/Hurwitz or Lyapunov bound and an argument for perturbations off the active face. The cap and its associated removal force remain modeling assumptions, and the mathematical certificate does not establish biological plausibility.

## 4. Reproduce

From this directory, after generating `late_equilibrium_candidates.json` with the preceding search if needed:

```
OPENBLAS_NUM_THREADS=1 python3 interval_equilibrium_certificate.py
```

The stored certificate output includes the actual contraction bounds and interval-tested upper-face margins. Dependencies include NumPy and mpmath. No deposited source or manuscript file was altered.
