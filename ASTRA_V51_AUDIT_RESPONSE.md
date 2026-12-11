# Astra v51 audit — verification and response

## Executive assessment

The review is substantively correct on the central mathematical
point: the first v51 all-times argument used the stage-endpoint
convolution value `J(K)` as an interior bound. That inference is false,
and the `K >= 6` all-times claim has been withdrawn. The corrected
theorem uses the global smoothstep speed bound and proves all-times
viability for `K >= 13`; the v49 final-time `K >= 5` theorem is
unaffected.

The other three proposals were checked and integrated as conditional
or restricted theorems with explicit hypotheses. They are not
presented as proofs of the full semantic, Whitney-strata, or
biological claims.

## 1. All-times viability: correction and strengthening

**Verified.** With `j_K(s)=6∫_0^s e^{-K(s-u)}u(1-u)du`, direct
evaluation gives `j_6(1/2)=0.2055082374...` and
`j_6(1)=0.1116619449...`, confirming that the endpoint value is not
the maximum.

**Corrected theorem.** For zero initial error and zero disturbance,
the tracking convolution gives
`E(t) <= ∫_0^t e^{-k(t-u)}||dot r(u)||du`. Since a smoothstep stage of
displacement at most `D` has speed at most `3D/(2T)`,
`E(t) <= 3D/(2K)` at every time. The pinned displacement bounds give
`D_F < 3.533569` and `D_R < 3.494346`. Therefore
`3(3.533569)/(2*13) = 10600707/26000000 < 0.40772 < 0.41`, and
`K >= 13` is sufficient with the global speed bound alone.

**Conservation-law sharpening (integrated).** The biomass readout was
also projected onto `ker S`. An exact rational residual certificate
gives `c_b = ||P_ker S e_bio|| <= 7051/10000 = 0.7051`, so
`|bio(z)-bio(r)| <= c_b ||z-r||`. This lowers the sufficient threshold
to **`K >= 9`** for the exact reference margin:
`c_b * 3(3.533569)/(2*9) < 0.415254 < 0.43048181205`.

**Exact margin.** The integrated H certificate verifies all 16 leaf
lower bounds exactly and gives
`eta_ref > 0.43048181205 > 0.41` over the conservative cut
`0.43850`, conditional on the exact leaf cover and accepted v49
displacement bounds. This replaces the earlier numerical-only margin.

**Scalar-envelope refinement (certified).** A 400-cell interval-
arithmetic certificate bounds the all-times scalar envelope at `K = 9`
by `0.5752849867537252`, and the readout error by
`0.4056334431600516 < eta_ref`. This improves the global-speed
estimate at the same threshold; it does not lower `K` below 9.

**Files:** `manuscript/all_times_viability_bridge.tex`,
`H_all_times_viability/all_times_viability_bridge.tex`, and
`H_all_times_viability/H_REPORT.md`.

## 2. Fixed constraint normals: flat transport

**Verified and integrated.** For a base-independent Hessian metric
`G = Hessian psi` and fixed full-row-rank `A`, the minimum-norm
horizontal lift satisfies `G ydot = A^T lambda`, so
`d/dt grad psi(y) = A^T lambda`. The invariants
`Z^T grad psi(y)` and the endpoint equations `Ay=b(theta)` give a
locally unique transport depending only on `b(theta)`. A closed base
loop returns the initial state.

The same endpoint is the unique minimizer of
`D_psi(y,y0)` subject to `Ay=b(theta)`. Thus continuous transport and
the finite Bregman adjustment coincide in this class.

**Scope recorded:** zero background velocity, base-independent metric,
and fixed constraint row space. A nonlinear response graph can be
flat in transport; the rotating normal `(1,-theta_2)` explains the
manuscript's positive-curvature example. Base-dependent metrics,
vertical backgrounds, and sequential L1 projection are not covered.

**File:** `manuscript/fixed_normal_flatness_v51.tex`.

## 3. Finite conical-star common frame

**Verified as a restricted construction and integrated.** On a finite
fan of polyhedral sectors with compatible face connections and
coherent apex identifications, radial parallel transport constructs
one piecewise-regular frame. In radial gauge,
`A_i(x)=integral_0^1 t x^j F_{ji}(tx)dt`, giving
`||A(x)|| <= M|x|/2` and the loop bound
`d_G(H_gamma,I) <= M r ell / 2` for a compact group with bi-invariant
metric.

The proof uses the stated face-intertwining and apex-coherence
hypotheses; it does not derive them from link triviality. Incompatible
apex labels and physical resets are separate obstructions.

A further bridge, `whitney_common_frame_v51.tex`, reduces the
stratification question to local conical structure and a gluing
cocycle. Local common frames exist on locally conical connection
data; for Whitney (b)-regular stratifications with Thom--Mather
control data this is the standard local input. A global frame exists
when the local frames glue, and the remaining global obstruction is
the cocycle rather than the Whitney singularities. A controlled-
contraction proposition extends the frame construction beyond radial
rays without claiming a curvature bound. Arbitrary measurable
connection representatives and noncompact groups remain outside the
scope.

**Files:** `manuscript/conical_star_frame_v51.tex`,
`manuscript/whitney_common_frame_v51.tex`.

## 4. Geometry of observable order effects

**Verified and integrated.** For compact independent endpoint sets
`Y_F,Y_R`, let `D=conv(Y_R)-conv(Y_F)` and
`m(a)=min_{d in D} a^T d`. Then:

- `m(a)>0` is exactly the independent-product robust order statement;
- `max_{||a||_2<=1} m(a)=dist(0,D)`, with the nearest-point readout
  `a*=d*/||d*||`;
- disjoint convex endpoint hulls are equivalent to a strictly robust
  linear order observable;
- Hausdorff perturbations `rho_F,rho_R` change `m(a)` by at most
  `||a||_*(rho_F+rho_R)`.

The pinned reference certificate gives
`m_ref(e_bio) >= 0.000358296402177`, and the v49 tracked transfer
gives `m_tracked(e_bio) >= 0.000286696402177`. Since the biomass
coordinate has unit norm, the tracked endpoint sets are separated by
at least that distance. The independent-product quantifier is
distinguished from a common-tie-break quantifier, for which jointly
realizable pairs are required.

**File:** `manuscript/order_observable_geometry_v51.tex`.

## Organizing principle

The response adopts the proposed ordering of claims:

1. order separation for declared intervention relations;
2. transport only after subdivision/reversal identities are proved;
3. common frames on compatible conical stars, with resets separate;
4. viability as a whole-trajectory bound distinct from endpoint sign;
5. cross-domain transfer only with a relation, readout, and comparison
   preserving the claimed conclusion.

This keeps order dependence, holonomy, and viability as distinct
mathematical statements.

## Remaining open items

- Curvature estimates for non-radial control data and noncompact
  groups; the frame-existence question is reduced to local conical
  structure plus the gluing cocycle.
- Exact certification of the remaining D/E items and the
  B-concrete A artifacts.
- Concrete biological kinetic realization and independent biological
  validation.
