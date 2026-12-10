# E — selector uniqueness and tolerance stability screen (v51 pass 1)

## Scope and status

This is a **numerical screening**, not an exact certificate. It covers
all 1,516 single-gene knockouts of iML1515 plus the wild type (1,517
instances). The selector is the deposited three-stage lexicographic
pFBA rule with the deposited seeded weight vector
(`seed = 20240901`), reimplemented directly from `iML1515.json` with
HiGHS and an independent AST GPR evaluator (no cobra). Complete
knockouts are modelled as `lb = ub = 0` on GPR-disabled reactions.

## Method

1. Stage 1 maximizes biomass; stage 2 minimizes `sum(f+r)` subject to
   the biomass floor; stage 3 minimizes `w.v` subject to
   `sum(f+r) <= s2 + pin_rel*max(1,|s2|)`, with the same
   `mu_tol = pin_rel = 1e-9` as the deposited engine.
2. **Optimal-face test.** Add the equality `w.v = w.v0` to the stage-3
   polyhedron and optimize two fresh generic linear functionals
   (seeds 777, 778). A different flux optimum is a direct numerical
   witness of non-uniqueness. The largest L1 change over the two
   functionals is reported.
3. **Tolerance sensitivity.** Repeat the selector with
   `(mu_tol, pin_rel)` scaled by 10, 100 and 1000, and report the L1
   change of the selected flux from the base run.
4. The b0116 face LP failed under the default HiGHS call. It was
   retried under 12 scaled/unscaled method/presolve configurations;
   all succeeded (`b0116_retry.json`).

## Results

- **1,517 / 1,517 instances are numerically stage-3 unique** at the
  base tolerances (optimal-face L1 change < 1.1e-8 in every case).
- **0 non-unique, 0 inconclusive, 0 lex-infeasible, 0 errors** after
  the b0116 retry. The 1,065 genes whose sole knockout disables at
  least one reaction are included; the remaining 451 genes have no
  sole-KO effect in this GPR model and coincide with the WT run.
- The result is consistent with the exact generic-weight theorem: the
  seeded weight behaves generically on these instances. It is not an
  exact proof, and it does not cover pair knockouts, other media,
  other models, or other selectors.

### Tolerance sensitivity (not exact stability)

| tolerance scale | max L1 change over all instances | instance |
|---|---|---|
| 10x | 4.55e-4 | b0116 |
| 100x | 5.00e-3 | b0116 |
| 1000x | 5.04e-2 | b0116 |

The changes grow approximately linearly with the loosened stage
tolerances. The screen supports numerical uniqueness at the declared
base tolerances; it does **not** establish exact tolerance stability.
An exact stability claim needs exact stage objectives and the exact
face/edge criterion of Definition `def:selector-realization-v50` for
each instance.

## Artifacts

- `screen_lex_uniqueness.py` - selector, optimal-face test,
  tolerance sweep (7-instance version)
- `screen_genome_wide.py` - parallel 1,517-instance driver
- `genome_wide_screen_v51.json` / `genome_wide_screen_v51.jsonl`
- `retry_b0116_face.py` / `b0116_retry.json`

## Next pass (E)

Move from numerical screening to exact certification: exact rational
stage objectives and the exact face/edge uniqueness criterion for
selected instances (starting with the pinned `zwf--gnd` case and a
small representative KO panel), and exact tolerance-stability
bounds where the exact stage objectives are available.
