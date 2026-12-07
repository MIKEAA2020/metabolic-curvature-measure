# Reproduce the enlarged joint-stage tolerance certificate (v48)

## Claim
For the pinned iML1515 `zwf--gnd` pair at `epsilon = 1/8`, the first-stage objective gap remains `1e-5`, while the conditional joint-stage gap is widened from `1e-5` to `1e-2` (a factor of 1,000). The exact forward-minus-reverse biomass bound is

**-358296402177/1000000000000000 = -0.000358296402177 < 0**.

The certificate also covers every smaller nonnegative joint-stage tolerance. It remains a static, pinned-model optimization result, not a claim about physiological kinetics or global trajectory tracking.

## Exact replay
From the repository root, with Python 3 and NumPy installed, run:

```sh
OPENBLAS_NUM_THREADS=1 python3 selector_gap_work/verify_direct_selector_lp.py \
  --joint-stage-tolerance 1/100 \
  --output verified_direct_selector_lp_joint_1e-2.json
```

The verifier keeps the exact v47 first-stage branch cover at gap `1e-5`, rechecks the 34 forward and 30 reverse joint-feasible competitors, replays stoichiometric interval propagation and all 16 branch leaves, and reconstructs the direct endpoint LP rows exactly. It re-evaluates the saved multiplier candidates from `direct_dual_4.npz` and `direct_dual_7.npz` against the enlarged joint-stage RHS using rational weak duality and finite-box residual correction. Solver status and numerical optima are not used as proof.

The certified forward component maximum is `872041425751853/1000000000000000`; the reverse signed component maximum is `-87239972215403/100000000000000`. Their exact sum is the displayed negative bound. The result summary is saved at `selector_gap_work/verified_direct_selector_lp_joint_1e-2.json`.

The first-stage tolerance is intentionally fixed at `1e-5`: the checked branch cover is for that class. Increasing the first-stage tolerance requires a new exhaustive cover, not just changing the command-line joint-stage parameter.

## Scope
The theorem is limited to this pinned model, pair, intervention depth, first-stage tolerance, and joint-stage tolerance. It does not extend to other gene pairs, biological validation, or a trajectory-tracking law. The LaTeX proof is `joint_tolerance_sign_v48.tex`, included in `companion_categorical_v46.tex`; the updated PDF has not been built because no TeX engine is available in the environment.
