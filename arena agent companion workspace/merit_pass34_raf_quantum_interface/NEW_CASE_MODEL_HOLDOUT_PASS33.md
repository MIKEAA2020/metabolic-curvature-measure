# New-case in-model holdout — pass 33

## Design

The pass-32 structural model choices were kept fixed and fitted to the original 50 cases. A seeded draw without replacement selected 150 previously unused cytosolic metabolites from the 989 remaining model metabolites before their knockout LPs were solved. The 5%-of-baseline severe-biomass-loss criterion and E14 exchange setup are the same as pass 31. This is a holdout in **metabolite cases**, not in model, laboratory, intervention protocol or biological data; model choices were exploratory, not preregistered.

The historical-rule score was reconstructed using one baseline and a separate unperturbed restored solve with the same deterministic solver, both shared across the 150 cases. It is not a separate dynamic recovery experiment or an exact replay of every historical solver state. The full data, including status and predictions, are in `evidence/holdout_pass33/holdout_model_results.csv`.

## Results

All 150 knockout LPs returned optimal status; 44 met the severe-loss criterion. Maximum balance residual was below 7×10⁻¹².

| Method | TN, FP, FN, TP | Accuracy | Balanced accuracy |
|---|---:|---:|---:|
| Majority | 106, 0, 44, 0 | 0.707 | 0.500 |
| Two-proxy structural tree | 104, 2, 43, 1 | 0.700 | 0.502 |
| Structural logistic | 96, 10, 35, 9 | 0.700 | 0.555 |
| Structural depth-two tree | 25, 81, 15, 29 | 0.360 | 0.448 |
| Structural depth-three tree | 56, 50, 18, 26 | 0.547 | 0.560 |
| Reconstructed historical rule, shared model | 98, 8, 2, 42 | 0.933 | 0.940 |

The historical-rule result extends the model-level pattern to new cases, but the predictor accesses the same model, optimization and related deletion protocol used to construct the outcome. It is not an independent biological predictor or evidence of recovery or causal internality. The structural feature groups are restricted and retain the historical outside-domain coding; other structural methods may perform differently. There was no prospective preregistration, and the revealed holdout is no longer untouched for further model selection.

## Mechanistic counterexamples

The two severe-loss cases missed by the historical rule are `2ippm_c` and `acg5sa_c`. In the chosen baseline optimal flux, `IPPMIa` and `ACOTA` carry negative flux approximately -0.443 and -0.291 respectively; each has positive written stoichiometric coefficient for the corresponding target. The intervention deletes those reactions but the historical score counts only their positive flux, giving zero. This is a concrete mismatch between the direction-insensitive deletion and the forward-only score. It is conditional on the selected optimum, not a uniquely determined physical rate.

## Verification

`checks/structural_holdout_pass33.py` fixes the sample using seed 20261201, reuses the archived model and pass-31 training cases, fits the pass-32 classifiers, solves all holdout LPs, and records per-case outputs. Scikit-learn version was 1.6.1. The main manuscript rebuilt twice (103 pages; unchanged supplement 15); searched logs contain no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. The structural check retained all 37 historical anchors and found no missing referenced figures. Independent intervention data, a stronger common-domain structural benchmark and a temporal recovery protocol remain open.
