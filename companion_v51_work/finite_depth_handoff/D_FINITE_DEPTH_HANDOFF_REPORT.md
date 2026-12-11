# D — exact finite-depth handoff audit (v51 pass 1)

## Scope

The v50 handoff criterion (Definition `def:finite-depth-handoff-v50`) is
applied to the four stored historical tangent histories of the two
non-pinned pairs, using a declared exact tangent problem and exact
rational arithmetic. This is an audit of the stored histories, not a
new biological or numerical experiment.

## Declared exact problem

Base point `x0` is the deposited rational WT reconstruction
(`companion_v41/exact_reference/wt_rational_reconstruction.json`,
exact `S x0 = 0`, all bounds). Stage bounds are the affine functions of
the historical finite-depth experiment, but scaled from `x0` rather
than from the archived binary64 WT:

```
disabled, x0_i > 0 : lb(eps) = (1-eps) lb_model, ub(eps) = (1-eps) x0_i
disabled, x0_i < 0 : lb(eps) = (1-eps) x0_i,  ub(eps) = (1-eps) ub_model
disabled, x0_i = 0 : lb(eps) = (1-eps) lb_model, ub(eps) = (1-eps) ub_model
otherwise           : lb, ub = model bounds.
```

Disabled reactions are computed by an independent AST GPR evaluation.
Stored tangent vectors are interpreted as exact binary rationals. For
each history and stage we compute exact tangent-box feasibility, exact
stoichiometric residuals, and the path-specific bound-lift radius
`eps_*` of Proposition `prop:finite-tangent-lift-v28`, including the
first crossing reaction/side/slack.

## Results

| pair / order | exact eps_* | lift to 1/8 (bounds) | exact tangent feasible? | first crossing |
|---|---|---|---|---|
| `sdhD--nuoG` forward (`b0722_b2283_rev0`) | **0** | no | no | stage 2, `NADH16pp` upper, slack 0, g < 0 (violation ≈ 1.86e-17) |
| `sdhD--nuoG` reverse (`b0722_b2283_rev1`) | **0** | no | no | stage 1, `NADH16pp` upper, slack 0, g < 0 |
| `zwf--gnd` forward (`b1852_b2029_rev0`) | **≈ 0.014977475084860178** | no | no | stage 1, `GLYCTO2` lower |
| `zwf--gnd` reverse (`b1852_b2029_rev1`) | **≈ 0.1836787337254617** | yes (bounds only) | no | stage 2, `ADNK1` lower |

The nonzero exact `eps_*` values for `zwf--gnd` reproduce the
manuscript's numerical crossings (≈0.0150 forward, ≈0.184 reverse).
For `sdhD--nuoG`, the nonzero stage crossings also reproduce the
manuscript (≈9.83e-05 at `PPPGO3` and ≈1.18e-05 at `MALS`), but stages
2 and 3 have `eps_* = 0` because the stored floating tangent vectors
violate two active upper-bound rows by about `1.86e-17`. All four
stored histories have nonzero exact mass residuals.

## Conclusions

1. **No stored historical tangent history is an exact finite-depth
   handoff at `1/8` under the declared rational-WT problem.** Three of
   the four stored histories rigorously fail the bound lift; the fourth
   (`zwf--gnd` reverse) passes the bound lift but has nonzero exact
   mass residual, so it is not an exact feasible history and its
   optimality has not been certified.
2. The `eps_* = 0` results for `sdhD--nuoG` are exact obstructions for
   the **stored floating vectors**. They do not prove that no other
   exact tangent history exists; constructing one requires exact
   re-optimization or a separately verified repair.
3. The pinned `zwf--gnd` finite-depth sign at `1/8` does not depend on
   this audit: the direct v48 endpoint certificate and v49 tracking
   budget already cover that case independently.
4. The historical `sdhD--nuoG` and `zwf--gnd` tangent trajectories
   remain numerical realizations, not hidden exact handoffs.

## Artifacts

- `exact_handoff_audit.py`
- `handoff_audit_v51.json`

The script re-checks model/reference SHA-256 hashes, all stage active
rows, exact mass residuals, and exact first crossings. Reproduce with:

```
cd companion_v51_work/finite_depth_handoff
python3 exact_handoff_audit.py
```

## Next pass (D)

Reconstruct exact tangent L1 optimizers (or exact repairs) for the
historical pairs. The existing exact first-stage reconstruction and
KKT verifier (`selector_gap_work/search_exact_dual_rref.py`,
`verify_exact_first_stage_optima.py`) provide the needed machinery:
exact active-set RREF for the primal, exact rational KKT dual for the
stage objective, and the same interval/slack machinery for the lift
radius. This is substantially larger than the audit above and should
be done per stage with independently checked duals.
