# Structural benchmark: deeper repair and upstream root cause — pass 30

## Does pass 29 merit improvement?

Yes. Its theorem and exact subnetwork obstruction were correct within their stated scope, but they did not establish that a nonzero steady-state witness was available in the full network, and they treated the upstream E14 flags as labels without yet tracing how those labels were produced. The feature-information ceiling remains a valid table theorem, but it describes historical flags—not demonstrated causal or dynamic information.

## Stronger positive result: a full-network witness

An independently constructed sparse FBA LP from the deposited iJO1366 JSON, using the historical E14 exchange setup and the model's core biomass objective, finds a nonzero steady-state flux at biomass `0.9823718127`. Its maximum mass-balance residual is about `1.3e-12` and its largest bound violation is zero to printed precision. This is a numerical, model-conditional witness that the 28-metabolite slice's exact zero-flux obstruction is not a full-network impossibility. It is not a physical measurement, a proof of biochemical causal closure, or a dynamic recovery trajectory. The archived model's byte identity with the historical dynamically loaded instance is unestablished.

## Deeper root cause: intervention and score are the same object

The upstream source constructs the forward-producer score `Q(v)=sum_{r in P} c_r max(v_r,0)` using reactions with positive target stoichiometry and then sets *every reaction in P* to zero for the knockout. Therefore, whenever the knockout solve is feasible, `Q` is identically zero by construction. This does not exclude production in reverse directions or imply loss of biomass or viability. On nonoptimal solve status the implementation also leaves the score at zero and records zero biomass, so the output alone conflates solver failure with a valid zero result.

The historical Boolean flag therefore reduces, under its implemented logic, to baseline and restored scores both exceeding the threshold. All 50 archived rows satisfy this identity: 29 exceed threshold at baseline, 28 at restoration, and 28 at both. Five positive flags have recorded knockout biomass above threshold. These checks do not reconstruct the historical solver statuses or establish actual biological causal classifications.

## Underlying optimizer-selection problem

For `fdp_c`, both reactions entering the historical score are forward-only, so the score is linear. Independent linear programs on the reconstructed full model's biomass-optimal face within `1e-8` find feasible score values 0 and approximately 7.784, each with small balance residuals. The archived baseline and restoration rows report about 7.784 and 0. Thus a restored FBA optimum can give a different score simply because the optimal face contains different flux selections. This supports optimizer-selection ambiguity; it does not establish the exact choices made by the historical solver or a physical recovery failure.

## Meta-level diagnosis and repair path

The issue is not just a missing LP constraint. The historical benchmark labels a response that the intervention algebraically forces, while restoration is read from a potentially nonunique optimization solution. Structural reachability, maintained flux, causal intervention and temporal recovery are therefore being compared without a common operational target. A noncircular reconstruction must specify monitored responses not fixed by the perturbation, retain solve status and feasibility separately, handle forward and reverse production, quantify optimal-face variability or prescribe a justified selection rule, and compare baseline, knockout and restoration on a common domain. Inferring dynamic recovery or causal internality additionally requires separately specified kinetics, interventions and evidence. The prospective comparative conjecture remains open rather than being falsely claimed as proved.

## Verification and deliverables

- `checks/e14_deletion_identity_pass30.py`: source-derived identity and 50-row join/count check; archived input source and CSV are in `evidence/structural_pass27/`.
- `checks/e14_full_model_flux_pass30.py`: full sparse FBA and FDP optimal-face sensitivity from checkpointed model JSON. It also checks the water/proton exchange changes; the reported biomass optimum was unchanged in these four explicitly tested medium variants.
- SHA-256 upstream source `c40bed17a6b4855eff7875b7848f51f9663f04f6390dd4712afbc8069089d6ce`; upstream CSV `6e93e02a54acfc664eaf3e3ad2fd1ed576d80c3b927a8396cac71faf7377c932`.
- Main PDF built twice, 101 pages; supplement unchanged at 15. Searched final logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. Structural reconciliation reports all 37 historical anchors and no missing figures.

This pass identifies and mathematically repairs what can be repaired from the available source and model; the prospective external causal comparison remains unfinished.
