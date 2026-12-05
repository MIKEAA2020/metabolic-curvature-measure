# Adaptive coordinate certification follow-up

## Result

The global order sign remains **unresolved**. This pass used the partially certified root relaxation itself to rank the next numerical interval candidates, rather than ranking only against the fully numerical FVA model. The heuristic ranking led to **200 new exact, independently verified inequalities**, covering 50 previously uncertified reaction-coordinate/order pairs in each direction.

Together with previous certificates this gives 207 distinct coordinate/order pairs, 101 forward and 106 reverse: 414 distinct upper/lower inequalities. Each is valid for every exactly feasible first-stage selection within the specified first-stage objective sublevel; none is merely a sampled result.

The root LP using only those exact intervals, outward-converted to binary64 for this numerical experiment, and conservative gap-based intervals everywhere else returned:

| Certified interval set used in numerical LP | Forward component | Negative-reverse component | Sum |
|---|---:|---:|---:|
| Initial 107 distinct pairs | 0.8892195431 | −0.8154090022 | +0.0738105409 |
| After adaptive batch: 207 distinct pairs | 0.8839329912 | −0.8316099561 | **+0.0523230351** |

The reduced numerical value indicates progress, but it remains positive. The outer LP solve and conversion to its floating representation have not been independently certified; these values are **not exact global bounds** and do not establish a sign or counterexample.

## Method and verification

`rank_adaptive_fva_targets.py` builds the conservative-plus-certified numerical relaxation, uses its LP marginals and secant coefficients to score remaining candidate interval refinements, and selects 50 per order. These scores are heuristics evaluated at the current numerical solution, not rigorous estimates of objective improvement. `certify_adaptive_coordinates.py` generates exact rational coordinate dual inequalities; `verify_adaptive_coordinates.py` independently reconstructs and checks all 200 of them after invoking the existing exact base-certificate verifier. Data are in `adaptive_coordinate_duals.json.xz` and `verified_adaptive_coordinate_summary.json`.

From the manuscript root:

```
python3 global_selector_explore/verify_adaptive_coordinates.py
```

`highspy` is needed for construction, not for verification. The checked sublevel is `||x−a||₁ ≤ U+10⁻⁵`, with the exact repaired reference and feasible first-stage objective U defined in the v36/v37 artifacts. It contains all 10⁻⁵-near-optimal first-stage choices.

## Remaining bottleneck

The new batch improved the partially certified-root estimate by about 0.02149, but the gap is still large compared with the numerical full-FVA estimate around +0.000478. Continue adaptive batching and exploit model structure or dual sparsity if available; then provide exact, independently checked outer-LP duals and, if necessary, exact branch coverage and leaf certificates. A different relaxation or a rigorously feasible sign-changing sequential construction may be more efficient than many batches. Neither the local v37 sign theorem nor biological interpretation is changed by this experiment.
