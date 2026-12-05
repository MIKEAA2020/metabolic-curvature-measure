# A rigorous bridge from clipped Euler to projected dynamics

**Status:** mathematical diagnostic and proposed research route, not a manuscript revision. The result below applies to the H/I/J rate fields as implemented, under the explicitly stated assumptions; the bound is general and likely very conservative. It neither certifies the deposited step size nor validates a biological model.

## 1. The bridge

Let `C = [0,B]^d` with `B>0`, let `P_C` be Euclidean projection onto `C` (coordinatewise clipping), and let `f:C→R^d` be Lipschitz with constant `L` and bounded by `M` in Euclidean norm. Consider the numerical iteration

```
x_{n+1} = P_C(x_n + h f(x_n)),    x_0 ∈ C.
```

Define `x_h(t)` by linear interpolation of the iterates. The natural continuous-time limit is **not generally the unconstrained ODE** `x′=f(x)`. It is the projected dynamical system

```
x′(t) = Π_{T_C(x(t))} f(x(t)),      x(0)=x_0,              (PDS)
```

where `T_C(x)` is the tangent cone and `Π` is Euclidean projection. Equivalently, almost everywhere,

```
x′(t) + n(t) = f(x(t)),   n(t) ∈ N_C(x(t)),
```

with the actual solution derivative selecting the tangent projection. Here `N_C(x)={n: n·(z−x)≤0 for all z∈C}` is the outward normal cone. On a box this gives, coordinatewise,

```
x′_i = f_i(x)               when 0 < x_i < B,
x′_i = max(f_i(x), 0)      when x_i = 0,
x′_i = min(f_i(x), 0)      when x_i = B.
```

For Lipschitz `f` on a closed convex set, the projected system has a unique absolutely continuous solution from each `x_0∈C`. Moreover, for every finite `T`, `x_h → x` uniformly on `[0,T]` as `h→0`. An explicit estimate is given below. This is a rigorous asymptotic bridge from object 1 (the clipped Euler map) to object 3 (a specified box-constrained continuous system).

## 2. Proof and quantitative finite-time estimate

For projection onto a closed convex set, `u=P_C(v)` iff `(v−u)·(z−u)≤0` for every `z∈C`. Write `v_n=(x_{n+1}−x_n)/h`. Projection gives

```
f(x_n) − v_n ∈ N_C(x_{n+1}),       ||v_n||≤M,       ||f(x_n)−v_n||≤2M.
```

The speed bound follows from nonexpansiveness of `P_C` and `P_C(x_n)=x_n`. On each interpolation interval `x_h′=v_n`, `||x_h−x_n||≤hM`, and `||x_h−x_{n+1}||≤hM`.

Let `x` be the projected solution and `e=x_h−x`. By the normal-cone inequality at `x_{n+1}`, using `x(t)∈C`,

```
(f(x_n)−v_n)·e ≥ −2M²h.
```

If `n=f(x)−x′∈N_C(x)`, then `n·e≤0` because `x_h(t)∈C`. Using Lipschitz continuity and Young's inequality yields, for almost every `t`,

```
(1/2) d||e||²/dt ≤ L||e||² + LMh||e|| + 2M²h
                 ≤ (L+1/2)||e||² + (L²M²h²)/2 + 2M²h.
```

Since `e(0)=0`, Grönwall's inequality gives, for `0≤t≤T`,

```
||x_h(t)−x(t)||²
 ≤ (4M²h + L²M²h²) [exp((2L+1)t)−1]/(2L+1).             (1)
```

Thus the error is `O(sqrt(h))` on each fixed finite time interval. The result assumes Euclidean projection, a common initial state, fixed vector field and fixed box. It is a worst-case bound; it can be much larger than the actual error and does not assert monotone endpoint convergence as h is reduced.

For completeness, uniqueness follows directly: if `x,y` solve the normal-cone formulation with normals `n_x,n_y`, monotonicity of `N_C` gives `(n_x−n_y)·(x−y)≥0`, so `d||x−y||²/dt≤2L||x−y||²`, and Grönwall applies. Existence and the equivalence to the tangent-projected derivative are the standard existence theorem for a Lipschitz perturbation of the normal cone of a closed convex set; the projection estimates above also provide the consistency needed for the convergence argument. This note does not purport to prove the general existence theorem from scratch.

## 3. Does it apply to H/I/J?

For each finite network the source calculates reaction rates as products of catalyst concentrations and factors `s/(K_m+s)` for positive substrate concentrations, with zero rates at nonpositive substrates or catalyst; dilution and food terms are affine. With the deposited `K_m=0.1>0`, all these functions restricted to the nonnegative compact box are Lipschitz and bounded. Each finite stoichiometric sum is therefore Lipschitz and bounded on `C=[0,100]^d`. The source uses exactly coordinatewise clipping, i.e. Euclidean projection onto this box, and its default initial state lies in the box. Consequently the bridge applies separately to each unperturbed H/I/J model and, after removing any fixed set of reactions, to each fixed knockout model.

This is an application of the mathematical theorem to the stated code structure, not a numerical evaluation of useful constants `L` and `M`. The sensitivity experiment in `NUMERICAL_PROTOCOL_FOLLOWUP.md` does not contradict the theorem: convergence is guaranteed only as h tends to zero, while the tested refinements need not yet be in an asymptotic regime. Conversely, theorem (1) does not demonstrate that `h=0.05`, or even the finest tested `h=0.00125`, is accurate. Its exponential factor could make a global Lipschitz certificate impractically loose.

## 4. Bridge to the unconstrained ODE—and the point where it breaks

As long as an unconstrained ODE solution `z′=f(z)` stays in the interior of `C`, the projected system satisfies the same equation, and uniqueness makes the two trajectories identical. More generally, an ODE trajectory that remains in `C` also solves the normal-cone inclusion with zero normal; uniqueness then identifies it with the projected trajectory. A sufficient condition for this to hold for every initial state is that the field be inward-pointing on every face: `f_i(x)≥0` when `x_i=0`, and `f_i(x)≤0` when `x_i=B`.

The independent ODE experiment reports that the default H/I/J trajectories first reach the upper face `GLU=100` around t=3.10–3.51 and later have coordinates far above 100. Thus the unconstrained trajectory cannot coincide with any box-constrained trajectory over the full interval to t=25. They coincide before the first exit, assuming the independently assembled vector field matches the source throughout that region; the single-point RHS check in the numerical report does not by itself certify that implementation equivalence. Contact with a face alone is not sufficient to prove divergence: an ODE can touch a face and turn inward. The later observed outside-box states do establish that the two *computed model trajectories* differ after exit, conditional on solver accuracy and faithful RHS transcription.

## 5. What the boundary term means

Writing `x′=f(x)−n`, the normal term `n` is an additional state-dependent constraint force. At a coordinate's upper face it removes any outward positive component; at the lower face it removes any outward negative component. It is not, without further modeling, a biochemical reaction or a measured exchange flux. On an upper face with `f_i>0`, the constraint silently removes material at rate `f_i`, changing balance laws relative to the unbounded reaction network. This is precisely why naming the projected limit does not establish biological validity or intrinsic self-maintenance.

A projected equilibrium is characterized by `f(x*)∈N_C(x*)`: inside the box its components satisfy `f_i=0`; at a lower boundary `f_i≤0`; at an upper boundary `f_i≥0`. It can therefore be a projected equilibrium without being an ordinary ODE equilibrium. Report any nonzero boundary-normal flux and state whether the cap is intended as a physical regulator, numerical guard, or modeling assumption.

## 6. Should this route be pursued?

**Yes, as a foundational repair and diagnostic—not as a shortcut to preserving the biological claims.** It identifies the exact continuous-time object approximated by the clipping scheme and gives a principled route to a well-defined existence/uniqueness statement. It also supplies a transparent audit trail for artificial boundary fluxes. This is more substantive than merely dropping the numerical claim.

Recommended sequence:

1. Specify whether the finite clipped map, the projected limit, or the unconstrained ODE is the intended benchmark and justify the concentration cap and its units. Do not present them as interchangeable.
2. Implement the projected field independently and compare solvers / tolerance and time-step refinements, paying special attention to switching at faces. Record coordinatewise boundary normal flux and duration, not only concentrations. Check projected-equilibrium residual `||Π_{T_C(x)} f(x)||` and viability; the original ODE residual `||f(x)||` measures a different property.
3. Obtain a verified, viable reference state (or explicitly formulate a periodic/time-dependent reference). Report whether it is interior or relies on boundary constraints. If no useful state can be established, retain the benchmark as an illustrative discrete toy rather than an evidence of continuous biological closure.
4. Define matched controls and distinguish knockout maintained through recovery from explicit restoration of reactions. Account for food resetting as an intervention, not spontaneous recovery. Only then rerun verdicts and uncertainty/sensitivity checks.
5. If the authors intend no external cap force, pursue the unconstrained ODE separately; determine whether its large values are admissible and whether later equilibria or bounded regimes exist. The present finite-time results decide none of those questions.

A useful next mathematical deliverable is a self-contained statement of the projected-limit theorem with precise assumptions and a locally sharp, computable error/residual certificate for the particular network, followed by numerical cross-validation. A true general biological equivalence remains unproved.
