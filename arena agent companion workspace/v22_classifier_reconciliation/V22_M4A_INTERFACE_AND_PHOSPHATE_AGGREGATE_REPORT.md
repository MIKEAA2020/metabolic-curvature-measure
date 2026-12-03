# M4a interface and phosphate aggregate recheck

## 1. Structural bridge assessment

The archived M4a L1-MOMA implementation uses fixed stoichiometric and deviation constraints and objective, WT-relative flux bounds affine in depth for each fixed disabled set, a preceding selected flux as the next reference, and positive/negative deviation variables with individual caps of 5000. Standard-form LPs can encode the moving box bounds as right-hand sides. This checks only the representation aspect of the conditional tangent result: common baseline, neighborhood feasibility, uniqueness of declared flux output and the required uniform properties are not established.

At fixed depth, exact L1 adjustment onto the fixed feasible set fixes any feasible reference: zero deviations yield objective zero, and objective zero requires the flux equal the reference. Thus any exact selection is idempotent when reapplied. An injective idempotent map on an invariant domain is the identity there; a nontrivial projection therefore cannot itself be an invertible smooth transport on such a domain. This is not an impossibility theorem for all extensions or lifts, and it does not rule out the piecewise-affine LP tangent bridge, which does not require invertibility.

The pinned-model numerical reproduction `m4a_projection_idempotence_probe.py` applies the two singles in sdhD–nuoG at depth .125, then reapplies each to its selected output. First objectives are 22.3440506103 and 15.6019710513; second objectives are zero, and numerical L1 flux changes are 5.22e-13 and 1.37e-13. Equality residuals are printed. The abstract idempotence statement is exact; these numbers are floating-point diagnostics.

## 2. Double knockout semantics

`m4a_gpr_joint_and_projection_check.py` parses the pinned iML1515 Boolean rules, comparing the union of the singly disabled reaction sets (the deposited implementation) with reactions disabled when both genes are set absent. In 19/76 archived pairs the latter contains additional reactions; all 19 are archived in the zero chi class. Their individual identities are in the output file. This is a distinction in the declared surrogate, not proof that all 19 scores change. For pfkA/pfkB, PFK is enabled under either single knockout but disabled jointly by its OR rule; its pinned WT flux is 5.7457138223.

`m4a_pfk_joint_gpr_test.py` contrasts the archived union-bound combined LP with a counterfactual combined LP adding the same WT-relative scaling bound for PFK. At depth .125 the direct WT-reference objectives are 0.3824516052 and 5.2753619902; at 1 they are 3.0596128412 and 43.0994018323. Depth 1 is the joint Boolean-knockout endpoint; interpolation at intermediate depths is one chosen counterfactual, not the unique biological prescription. Both counterfactual sequential selected fluxes give near-zero open-path differences (2.3e-12 at .125, 8.8e-12 at 1); these selected outputs do not certify exact uniqueness or exhaust other selector choices. The modified direct objective is not the chi statistic. Mass residuals and intermediate .5 results are in the output. None of this changes the original archived CSV.

## 3. Phosphate row-to-aggregate arithmetic

`phosphate_aggregate_recheck.py` independently evaluates Pearson correlation of ln(1+kV) with delta_b from the deposited post-correction plain and pFBA rows. The 10 coefficients (three iJO and two iML conditions, two arms) match all 10 manuscript table entries to three decimal places. Samples are 1367 and 1516 rows respectively; exact values are in the output. This does not rerun optimization, validate the substring GPR patches, reproduce held-out AUC/MCC, or resolve the historical iML pFBA selected-vector difference. Raw prepatch phosphate rows and the remaining aggregates are still open.

## Integration and preservation

The manuscript now records both interface obstructions, the pair-specific counterfactual, and the limited aggregate check near the relevant claims. Built twice, 130 pages, no detected undefined-reference or overfull warnings. The preserved four v21 files verified against their original hashes (the check must run from the v21 directory). A supplement-wide audit and a full submission review remain outstanding.

## Later follow-up
The phosphate held-out AUC/MCC pairs that were open at this checkpoint were subsequently reproduced from the saved rows using the archived seed-42 logistic protocol; see `V22_CLASSIFIER_RECONCILIATION_REPORT.md`. This does not address the remaining historical prepatch and optimization limitations.
