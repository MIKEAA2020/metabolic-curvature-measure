# Adjudication of the Astra/Sonnet main-manuscript improvements audit

**Review date:** 2026-12-07
**Primary audit reviewed:** `astra and sonnet main mc improvements.txt`
**Related reviews inspected:** `sonnet main mc v37 audit.txt`, `completed_sonnet_main_mc_v37_audit.md`, and `completed_sonnet_main_mc_v37_audit_v2.md`
**Source directly inspected:** `arena agent main workspace/audit_package/journal_manuscript_v37_audit_integrated.tex` in the current worktree.

## Executive disposition

The combined audit is unusually useful: it identifies the strongest interpretation of the sampled score, separates path effects from changes in the selected map, and points toward the selector-independent optimal-flux set as a better long-term organizing object. Its exact algebraic corrections are mostly sound. It is **not** a substitute for rerunning the metabolic analyses, certifying the full optimal-set fan, validating new biological predictions, or reviewing every proof and citation.

Three requested v37 arguments were checked directly below. The periodic quadratic-exactness proof, the quotient/interiority argument for the dual-face identity, and the finite-PWA one-dimensional total-variation extension are valid under their stated hypotheses. The active integrated source contains those repairs. The current source also had a remaining signed-curvature error in its planar angle-defect discussion; I corrected its statement and proof sketch in the worktree. That convergence step still relies on the cited polyhedral-curvature theorem and its mesh hypotheses; it is not an independent proof of that theorem.

The earlier Sonnet reports identify their source as `journal_manuscript_v37_audit_implemented.tex` at commit `c273c10`. That provenance is stale relative to this review: the current branch starts at `b7fa3b1`, and the source examined here is the separate, locally modified `journal_manuscript_v37_audit_integrated.tex`. I checked the current file rather than treating earlier report status as evidence about it.

## 1. Explicit verification of the three requested proof repairs

### 1.1 Periodicity proves quadratic exactness only for a full period block

Let the mesh be translation-periodic with lattice `h Lambda`, let
`q_H(x) = 1/2 x^T H x` for symmetric `H`, and let `I_h` be the
translation-equivariant P1 interpolant on the infinite mesh. For every
lattice translation `a`,

`q_H(x+a) - q_H(x) = x^T H a + 1/2 a^T H a`

is affine. Since P1 interpolation reproduces affine functions,

`u_h(x+a) = I_h(q_H(·+a))(x) = u_h(x) + q_H(x+a)-q_H(x)`.

Thus `e_h = u_h-q_H` is periodic, as are its distributional first
derivatives. Since `D^2 q_H=H`,

`D^2 u_h = H dx + D^2 e_h`.

On the period torus, the integral of a distributional derivative of a
periodic vector field against the constant test function is zero, so
`integral D^2 e_h = 0` and `integral D^2 u_h = |Q_h| H`. Cellwise
integration by parts identifies this Hessian integral with the signed
facet-jump sum **only when each quotient facet orbit is counted exactly
once**. If there are several simplex/facet orbits per period, the
reconstruction cell must be the entire fundamental block; a smaller
simplex cell need not be quadratically exact. This proves the source's
periodic repair and also makes clear why homogeneity alone would only
produce an arbitrary linear map on symmetric matrices, not the identity.

The argument does not justify clipped boundary cells of arbitrarily
small volume. The source's full-block/neighborhood hypotheses and
separate boundary-layer estimate are necessary parts of the stated
`O(h)` reconstruction claim.

### 1.2 Dual-face lineality and interior-point hypotheses

For

`D = {(y,w+,w-): S^T y + w+ - w- = c, w+,w- >= 0}`,

a lineality direction must have zero `w+` and `w-` components: a
nonzero component cannot remain nonnegative for both signs of an
unbounded line. The equality then gives `S^T z=0`. Hence the full
lineality is exactly `L={(z,0,0):S^T z=0}`. The dual objective and
parameter-slope map are constant on those cosets, so the quotient is
the appropriate pointed polyhedron; an unquotiented vertex argument
would fail when stoichiometric rows are dependent.

For `g=-Phi`, the negative dual objective is a family of affine lower
planes and strong duality gives `g(theta)=max_d C_d(theta)` wherever
the primal is feasible with finite optimum. Pointedness gives a finite
vertex representation after quotienting, and the active slopes are the
subdifferential **provided `theta_v` is interior to a neighborhood on
which the value is finite**.

The open-ball hypothesis is what rules out nonzero recession slopes of
the active face. If `r` is a recession direction of the active face,
then `C_r(theta_v)=0`. Its slope is `T(r)`. If `T(r) != 0`, openness
allows `theta_v + epsilon T(r)` to remain in the finite-value
neighborhood, and

`C_r(theta_v + epsilon T(r)) = epsilon ||T(r)||^2 > 0`.

Moving arbitrarily far along the active ray would then make the dual
maximum, hence `g`, infinite at that nearby point, a contradiction.
Thus `T` kills the active recession cone; its image is a bounded
polyhedron and hence a compact polytope. Its image is the convex hull
of the active affine slopes, which is `partial g(theta_v)` and gives
the Monge--Ampere mass formula. At a parameter-domain boundary this
argument fails: the extended-real subdifferential can include an
unbounded normal cone. The source now states that no finite boundary
atom formula is claimed. The hypotheses and proof are mathematically
consistent as written.

### 1.3 One-dimensional total variation for finite PWA data

For a continuous PWA `f` with finitely many interior breakpoints
`xi_k`, its distributional Hessian on `(a,b)` is
`mu = sum_k J_k delta_{xi_k}`, where `J_k=f'_+(xi_k)-f'_-(xi_k)`,
so `||mu||_TV=sum_k |J_k|`.

Let `Delta` be the minimum separation among breakpoints and from the
breakpoints to the endpoints. If the maximum partition width satisfies
`h < Delta/2`, no interval contains two breakpoints and two breakpoints
cannot affect one common partition node. A breakpoint on a node creates
one secant-slope jump equal to `J_k`. A breakpoint strictly inside one
interval makes that interval's secant slope a convex combination of
the adjacent constant slopes; the two neighboring secant-slope changes
have the sign of `J_k` and absolute values summing to `|J_k|`. These
contributions are disjoint across breakpoints. Since
`||D^2 f_h||_TV = sum_i |s_(i+1)-s_i|`, the interpolant's total-
variation **mass** equals `sum_k |J_k|` for every sufficiently fine
partition, even for nonconcave finite PWA functions. In the concave
case the jumps have one sign and telescope to `f'_+(a)-f'_-(b)`.
This is not convergence in the total-variation norm of the difference:
for nonzero smooth `D^2f dx`, the discrete facet measure and the smooth
volume measure are mutually singular.

The separation, endpoint, and open-interval conventions in the
integrated corollary are sufficient; this is a valid extension beyond
the theorem's `C^2` setting.

## 2. Adjudication of the combined Astra/Sonnet recommendations

| Recommendation | Disposition | Adjudication |
|---|---|---|
| Explain the reference score by glucose sensitivity times changes in the imposed uptake velocity | **Accept; theorem is in the current source** | The affine-map reduction follows by substitution into the normalized second difference. The support function of `conv{+/- b_j}` is exactly `max_j |k_r^T b_j|`. The oxygen and affine-fit residual bounds follow from the sup-norm triangle inequality. This explains a score on an affine sampled map; it does not prove a biological coefficient or burden-ranking equivalence. The proposed matched burden/sensitivity analysis remains a separate empirical test. |
| Replace isolated-event-only sampling language by the triangular observation formula | **Accept; theorem is in the current source** | Pairing `D^2 f` with the triangular hat gives the centered finite difference exactly, including smooth curvature, overlapping events, phase bias, and omitted-end attenuation. For a single jump at phase `alpha`, the peak is `|J|max(alpha,1-alpha)`; summing the two signed affected stencils recovers `J` only when event neighborhoods are disjoint and fully observed. The raw published maximum should not be silently redefined. |
| Integrate line-crossing slope jumps to recover a Hessian-TV quantity | **Accept with stated scope** | For scalar continuous PWA data, the crossing jump contributes `|a_F||u.n_F|`; projected facet area contributes a second `|u.n_F|`. Averaging squared direction cosine over the sphere gives `1/p`. The result uses a uniform direction and Lebesgue offsets and yields `1/p` times the Frobenius TV of the rank-one scalar Hessian. It is not the entrywise norm, a gene maximum, or what uniformly sampled endpoints automatically estimate. The current source states the hypotheses and proof. |
| Keep the value/selected-flux residual `e=Phi-c^T v_selected` | **Accept; theorem is in the current source** | The distributional identity is exact. A pointwise tolerance bound on `e` does not bound its raw derivative jumps. Equality of the Hessians is equivalent to `e` being affine on a connected open domain, not necessarily zero. Numerical feasibility error and the exact lexicographic band must be kept separate. |
| Correct the squared-displacement epistasis null | **Algebra verified; additive-null reanalysis exists, vector-level follow-up remains blocked** | With `x=v_i-v_0`, `y=v_j-v_0`, `z=v_ij-v_i-v_j+v_0`, exact expansion gives `epsilon=2 x^T y + 2(x+y)^T z + ||z||^2`; exact vector additivity (`z=0`) can still yield a nonzero squared-norm interaction. The current integrated source and `M1_M3_EVENT_AND_ADDITIVE_NULL_AUDIT_2026-12-07.md` report the thresholded `Q_t(x+y)-Q_t(x)-Q_t(y)` null, recomputed at each cutoff. At the primary cutoff, the null overlap correlations are at least as large as the observed score correlations, so the overlap association alone does not establish nonadditive rerouting. The double-KO flux vectors were not deposited; therefore `z`, `||z||`, and the signed vector-level excess cannot be reconstructed from current files. A paired-vector deposit or new double-KO solves are required for that stronger test. |
| Change the biological design to distinguish schedule, burden, sensitivity, and crease hypotheses | **Good design proposal; not a result** | A reference path without a resolved selected-flux Jacobian change cannot identify a crease-specific transcription effect by regression adjustment. Discordant matched conditions, independently checked straight probes, reaction-level data, held-out trajectories, and dependence-aware resampling are sensible future discriminators. They require new data/design or analysis and must not be presented as current evidence. |
| Replace the selected flux vector with the support function of the projected optimal set `Q(theta)` | **Strong organizing proposal; theorem requires carefully declared scope** | For a nonempty compact convex `Q`, its support function identifies `Q`, and `partial_w H(theta,w)` is the exposed optimal face. Minkowski affinity is equivalent to affinity of `H(.,w)` for every readout direction `w`. A finite fan representation is plausible and provable for a fixed finite RHS-parametric polyhedral model with a fixed projection and compact nonempty fibers: enumerate projected vertices/active sets, refine environmental cells, and take the common normal fan. It may be computationally infeasible at genome scale. A finite sample of directions can **falsify** Minkowski affinity when it finds a nonaffine readout; it cannot **certify** the universal all-directions property without fan coverage or another proof. Keep exact biomass-optimal, exact growth-and-parsimony-optimal, and tolerance-banded sets as distinct `Q`s. |
| Classify events as unavoidable, optional, or undetected over fixed linear selectors | **Accept conditionally** | The `min/max` jump bounds are meaningful only over the complete declared finite set of generic readout cones and with the **same fixed readout** on both sides of the facet. `U=0`, `L=0<U`, and `L>0` then classify that observable within that family. A few random seeds can witness possibility or refute unavoidability; they cannot certify impossibility or universal inevitability. The classification does not cover nonlinear or parameter-dependent selection rules. |
| Use straight transverse probes to identify a selected-map crease tensor | **Accept conditionally** | Across a single local facet, continuity gives `K_+-K_-=a n^T`. With consistently oriented probes through that same facet and a full-row-rank direction matrix `U`, `Y=(K_+-K_-)U` identifies the tensor as `Y U^dagger`; noise is amplified by the condition number of the probe geometry. Probes crossing different facets or using inconsistent side orientation do not identify one tensor. |
| Connect four-corner interactions to mixed Hessian mass | **Accept with interpolation/boundary qualification** | For a specified continuous PWA scalar readout on a neighborhood of the parameter rectangle, the four-corner difference is the signed mixed distributional Hessian over the rectangle, subject to boundary coincidences being handled. Creases can contribute with sign and cancel. Four genotype endpoints alone do not identify the interior titration surface; imposed GPR-capacity creases must be separated from downstream LP rerouting. |
| Make model refinement distinct from environmental-grid refinement and smoothing | **Accept** | Hausdorff distance between compact convex sets equals the sup difference of support functions over unit directions. A uniform support-function error `delta` yields the stated distributional second-derivative test bound and an `O(delta/sigma^2)` smoothed bound. Uniform convergence does not control raw Hessian TV: triangular waves with vanishing amplitude and fixed slope can have diverging crease mass. These are three different limits. |
| Repair graded-mesh, flat-norm, local-reconstruction, and terminology claims | **Accept; most repairs are already integrated** | Local `h_T` charging proves the TV upper bound under shape regularity without quasi-uniformity; one integration by parts against compactly supported Lipschitz tests gives the direct `O(h)` KR bound; pushforward variation is controlled on assigned preimages, not necessarily the receiving cell alone; facet-supported measures are not point atoms for `p>1`. |
| Restrict single-gene concavity to a reference-anchored knockdown axis | **Accept; current source is scoped this way** | Holding all other activities at `1` and varying one in `[0,1]` makes each nested min/max rule affine or constant along the axis. With another OR branch fixed below `1`, `max(t,a)` is a counterexample to an unrestricted single-axis concavity claim. The current proposition and proof state the anchored restriction. |
| Repair the Gaussian/angle-defect “sec law” | **Accept; source corrected in this worktree** | The signed Gauss-map Jacobian is `det(D^2u)/(1+|grad u|^2)^(3/2)`; the unsigned Jacobian has `|det(D^2u)|` and cannot equal signed saddle curvature. Also, `K dA` is the intrinsic curvature measure: its density against projected parameter area contains `dA/dtheta=sqrt(1+|grad u|^2)`. That sec factor is an area conversion, not bias in the intrinsic measure. Use signed spherical area/multiplicity, exclude boundary defects unless treated separately, and verify the cited polyhedral-curvature theorem's hypotheses. |
| Reconcile the iJO1366 event wording | **Resolved in current integrated source** | The source now describes one thresholded support transition between samples 114 and 115 and two adjacent stencil labels, explicitly not two independent chamber events or path corners. The binding-mask and basis-certification limits are stated. |
| Reorganize around a running example, claim ledger, and split theory from empirical evidence | **Accept as editorial advice** | The running two-pathway example correctly separates objective-visible from selector-visible creases when `a=b`; the source now explicitly says objective-visible walls are determined by the value function while objective-invisible flux creases may also occur. A claim ledger is useful, but it should not replace local hypotheses or artifact-level traceability. A two-paper split and prevalence study are editorial/research decisions, not mathematical requirements. |

## 3. Steelman and limits for the selector-independent proposal

The support-function approach is the strongest new idea in the combined
audit. It can unite coordinate flux ranges, the value function, fixed
linear tie-breaks, and joint reaction trade-offs without pretending
that one tie-break is the entire model. Its strongest defensible
version is:

1. Declare the pre-final-tie-break feasible set and the projection to
   physical fluxes. State whether it is the exact biomass-optimal set,
   exact growth-and-parsimony set, or implemented tolerance-banded set.
2. Fix the environmental domain and require nonempty compact fibers.
   Parameters must enter through a fixed constraint matrix and
   piecewise-affine right-hand sides for the stated finite
   polyhedral-fan theorem. Cost parameters and matrix parameters need
   separate theorems.
3. Treat a readout direction `w` as fixed across the path/facet when
   making selector-comparison claims. A parameter-dependent `w(theta)`
   is a different selection model.
4. Call a selector “generic” only after specifying the metric/scaling
   of flux space and excluding the finite union of normal-fan walls.
   The manuscript's positive-coordinate weight distribution is not
   isotropic; five seeds are a small sample of that declared law, not
   the classical Steiner point and not coverage of the full fan.
5. Interpret a finite normal-fan partition as a finite mathematical
   representation, not a tractable genome-scale algorithm. Exhaustive
   coverage or a certified low-dimensional projection is needed for
   universal claims.

The proposed running example checks out: with
`Q(theta)={(v1,v2): v1+v2=s, 0<=v1<=c, 0<=v2<=d}` and
`s=min(theta,c+d)`, the feasible interval for `v1` is
`[max(0,s-d), min(c,s)]`; the `v1`-maximizing and `v2`-maximizing
selectors see different optional kinks, while `v1+v2` has the common
value crease at `c+d`. This is a good minimal example for the
value/selector/optimal-set distinction.

The suggested strictly convex selector is a valid unique continuous
piecewise-affine response under positive-definite quadratic objective
and the stated parametric-polytope assumptions, but it remains one
canonical choice, not a selector-independent answer. An isotropic
average of exposed points gives the Steiner point under a declared
Euclidean metric; the current positive-only random tie-break law is a
different, non-isotropic average. It should not be described as the
Steiner point without changing the law.

## 4. Review of the three Sonnet v37 audit files

The original 77-line Sonnet audit correctly flags: uniqueness versus
boundary matching in a fixed-matrix RHS-parametric class; split-variable
genericity needing to act on projected flux; the unsupported scalar
quadratic-exactness inference; dual lineality; the need for interiority
in the dual-face formula; the PWA one-dimensional TV extension; and
several scope/terminology issues. The two completed reports preserve
those core findings. Version 2 adds exact TV-ratio arithmetic and a
numerical check of the mean-W1 normalization.

The active integrated source now includes the Hoffman continuity
corollary, projected-flux genericity, the periodic quadratic proof,
the dual quotient and open-ball argument, the PWA TV corollary,
`C_c^2` mollifiers, local shape-regular TV charging, and the direct
compact-support `O(h)` KR estimate. The exact checks in the v2 artifact
reproduce `383/128 = 2.9921875` and `891/640 = 1.3921875`; the
mean-W1 limit constant for the uniform distribution is
`(pi/8)*sqrt(2/pi) = 0.3133285343`, not `pi/8 = 0.3926990817` for
the stated normalization. The fresh simulation in this review used
2,000 repetitions at `n=1000` (`0.311945 +/- 0.002985`) and 500 at
`n=10000` (`0.303112 +/- 0.006103`), consistent with the corrected
constant. These are numerical checks, not a proof of the general
limit theorem.

One additional mathematical correction was needed in the integrated
source: its earlier proposition called the absolute Gauss-map Jacobian
`det(D^2u)/W^3`, which is false at saddles, and called the sec factor a
bias in “intrinsic curvature.” The source now uses the signed Jacobian,
identifies the limit as `K dA`, and states that `W=dA/dtheta` is a
reference-area conversion. The convergence argument remains explicitly
conditional on the cited polyhedral curvature-measure result. The
separate claim that boundary matching is redundant remains restricted
to the fixed-matrix, fixed-objective, nonempty compact-fiber class;
parameter-dependent objectives are outside that corollary.

## 5. Work performed and verification boundary

- Updated the integrated v37 manuscript's objective-visible wall
  wording and corrected the planar signed angle-defect / Gauss-map
  statement and its curvature-measure interpretation.
- Ran `verify_v37_audit_integration.py`: **PASS**.
- Ran `verify_v37_integrated_structure.py`: **PASS** (77 unique labels,
  all references resolved, paired environments, balanced braces).
- Ran `verify_v37_build_inputs.py`, then checked the generated
  `V37_BUILD_INPUTS_SHA256.txt`: **PASS**, all nine listed build inputs
  verified.
- Ran `verify_v37_audit_math.py` with the workspace's temporary
  numerical dependency path: exact TV fractions and mean-W1 constants
  reproduced; simulations match the values above.
- Reran the deposited iJO1366 event-alignment and M3 cutoff-sweep
  checkers with the temporary numerical dependency path: **PASS**.
  These are artifact-level checks only; no LP or double-KO solves were
  performed.
- No LaTeX engine was available for a fresh v37 build. The named
  verification scripts are structural/artifact checks; they are not a
  compiled-PDF check or a complete independent review of every theorem.
- No genome-scale support-function fan, vector-level `z` analysis or
  new double-KO solve, transcript comparison, random-line study,
  prevalence study, or three-parameter validation was run as part of
  this adjudication. The existing cutoff-swept additive-vector null is
  documented in the linked M3 audit and current integrated source.

The audit is therefore **adjudicated mathematically where stated,
partly implemented, and not empirically complete**. The raw 472-line
Astra/Sonnet file is preserved unchanged; this file records the
adjudication rather than rewriting the reviewers' original text.
