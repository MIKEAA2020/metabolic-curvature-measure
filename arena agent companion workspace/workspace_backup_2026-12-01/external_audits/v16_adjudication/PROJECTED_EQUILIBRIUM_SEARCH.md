# Candidate constrained equilibria for H/I/J

**Date:** 1 December 2026. This continues `LONG_HORIZON_PROJECTED_DIAGNOSTIC.md`. It is a numerical investigation, not a manuscript revision or a rigorous existence, uniqueness, stability, or biological-validation certificate.

## 1. Approach

For the projected system on `C=[0,100]^d`, a stationary point must satisfy the complementarity condition

```
f(x*) ∈ N_C(x*),  equivalently x* = P_C(x* + f(x*)).
```

The **natural residual** is `||x−P_C(x+f(x))||∞`. Unlike the tangent-projection residual used in the preceding report, this is a continuous function of x when f is continuous. A small residual is an informative numerical check, not by itself a rigorous enclosure of a true root or an error bound on the state.

The initial trial used cap faces active at t=100 and solved `f_i(x)=0` for the remaining coordinates. This succeeded for J but not for H or I; in particular, H's returned point violated an upper-face sign condition. I then integrated the boundary-penalty approximation through t=1000, inferred candidate active faces there, and repeated the free-coordinate root solve using SciPy `root`. I checked the raw box bounds, free-coordinate equations and upper-face signs independently of the solver's success flag. The kinetics are independently transcribed from the deposited source; the previous report contains cross-checks of that transcription.

## 2. Late-time candidates at cap 100

| Network | Solver-reported root convergence | Natural residual | Upper-cap coordinates | Smallest outward fᵢ among cap coordinates | Nonfood coordinates below 0.1 |
|---|---|---:|---:|---:|---:|
| H | yes | 1.08×10⁻¹³ | 10 | 5.00053 | 7 of 44 |
| I | yes | 8.17×10⁻¹⁴ | 10 | 4.99996 | 7 of 46 |
| J | yes | 1.92×10⁻¹³ | 28 | 4.99661 | 9 of 50 |

All three candidate vectors satisfy the box bounds in the computed output; none has a lower-bound coordinate selected as active. All displayed cap forces are strictly positive numerically. Their full coordinates and upper-active species are in `late_equilibrium_candidates.json`.

The maximum absolute raw rate `||f(x)||∞` is approximately 997.02, 1,094.65 and 1,866.48, respectively. In each case the largest upper-face component is GLU. These small complementarity residuals coexist with large **constraint removal terms**; the candidates are not equilibria of the unclipped ODE. Treating those terms as legitimate physical removal or regulation needs independent justification.

### Coordinates below the illustrative 0.1 threshold

| Network | Nonfood species (approximate values) |
|---|---|
| H | G6P .02009; FBP .02828; PEP .03596; AcCoA .03440; ASP .03578; Glycogen .00823; PolyP .01707 |
| I | G6P .02096; FBP .02969; PEP .03796; AcCoA .03751; ASP .03908; Glycogen .00755; PolyP .01388 |
| J | G6P .00742; FBP .02947; PEP .04054; AcCoA .01306; ASP .04609; Glycogen .00521; PolyP .09353; DHAP .09124; G3P .09124 |

Accordingly, these candidates fail an **all-nonfood-concentrations-at-least-0.1** viability condition. Whether that is the manuscript's intended set of essential coordinates is a separate interpretive question; do not infer failure under an unspecified viability definition. This numerical search does not exclude other viable equilibria or trajectories.

## 3. Stability evidence and limitations

For each candidate I approximated the Jacobian of the free-coordinate vector field on its inferred active face by central finite differences. Its largest eigenvalue real part was approximately −0.03615 for H, −0.03590 for I and −0.05000 for J. With strictly positive upper-face outward rates, these are **encouraging local stability indicators** for the inferred face, but they do not by themselves prove stability of the full constrained system: the candidate roots, active set and eigenvalue bounds have not been rigorously validated, and perturbations off the face require a separate argument. No global convergence or uniqueness is established.

The ε=.0001 BDF long trajectories also show decreasing natural residuals from t=100 to 1000; at t=1000 the reported values are about 1.00×10⁻⁹, 3.70×10⁻⁹ and 1.48×10⁻¹⁰ for H/I/J. This is consistent with approach to the candidates but is not a proof of the limit, nor a certificate independent of the penalty implementation. Early active-set failures show why solving from a single finite-time active set must not be treated as a general equilibrium algorithm.

## 4. Where this leaves the research route

The projected model now has concrete, numerically well-resolved equilibrium **candidates**, not merely a limiting theorem. They expose two substantive obstacles to the benchmark's intended claim: pronounced dependence on upper-bound constraint forces and sub-threshold nonfood coordinates under a natural strict viability reading.

The strongest next mathematical step is interval-validated verification of a nearby free-coordinate root, strict complementarity, and a rigorous local stability certificate, with all assumptions and tolerances recorded. In parallel, the biological/modeling question is whether the upper-bound removal mechanism and the chosen viability set are legitimate. The latter cannot be decided by numerical precision alone. If an all-nonfood threshold is intended, search for other basins or revise the model and rerun; do not relabel the present candidates viable. No knockout/recovery verdict has been recomputed.

## Reproduction

Run from this directory:

```
OPENBLAS_NUM_THREADS=1 python3 active_equilibrium_check.py
OPENBLAS_NUM_THREADS=1 python3 late_equilibrium_search.py
```

Outputs: `active_equilibrium_check_output.txt`, `active_equilibrium_candidates.json`, `late_equilibrium_search_output.txt`, `late_equilibrium_candidates.json`. The first script records the t=100 active-set failures; the second records the successful numerical searches and finite-difference diagnostics.
