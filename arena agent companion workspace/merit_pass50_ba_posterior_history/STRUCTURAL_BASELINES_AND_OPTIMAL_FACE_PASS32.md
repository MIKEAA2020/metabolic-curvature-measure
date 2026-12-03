# Richer structural baselines and shared optimal faces — pass 32

## Purpose

Pass 31's two historical structural bits were too weak to support a broad comparative claim. This pass explores richer structural-only predictors and identifies an exact mathematical dependency between baseline optima and knockout biomass. Neither is independent biological validation.

## Exploratory 50-case comparison

Using the pass-31 severe-loss outcome under the declared E14 medium, five-fold stratified predictions were generated with seed 7321. Structural inputs consist of counts of positive/negative-stoichiometry reactions, relevant bounds/reversibility, gene-rule presence, reaction sizes, and the two historical proxy bits. The logistic feature scaler is fitted separately in each training fold. No biomass outcome or historical flag is used as an input feature. Fold membership and per-case predictions are saved.

| Predictor | TN, FP, FN, TP | Accuracy | Balanced accuracy |
|---|---:|---:|---:|
| Majority | 27, 0, 23, 0 | 0.54 | 0.500 |
| Two-proxy depth-one tree | 23, 4, 17, 6 | 0.58 | 0.556 |
| Structural logistic | 20, 7, 18, 5 | 0.50 | 0.479 |
| Structural tree, depth two | 13, 14, 12, 11 | 0.48 | 0.480 |
| Structural tree, depth three | 13, 14, 11, 12 | 0.50 | 0.502 |

The historical flags agree with 45/50 outcomes on the same cases (TN 22, FP 5, FN 0, TP 23), but these flags are **not out-of-fold predictions** and share the model and related knockout process. Their 0.90 in-sample agreement is not directly comparable as an independent validation result. The sample contains only 50 selected cases, the exploratory models and split were not preregistered, and no uncertainty interval or external cohort is available. These particular structural predictors' performance does not prove that structural methods in general lack predictive information.

## General mechanism: deletion and optimal faces

For any feasible set F with attained finite maximum b*, deleting reactions P gives a restricted feasible set F_P. If its maximum is attained, knockout biomass equals baseline biomass exactly if and only if the baseline optimal face contains a flux that already sets every reaction in P to zero. A strict decrease therefore means *every* baseline optimum uses at least one deleted reaction. This elementary but general result explains why a knockout outcome and baseline flux activity share optimizer-level information. It does not imply that the historical forward-producer score is a sufficient statistic, nor that optimization dependence is a biological causal mechanism.

## Verification and remaining gap

`checks/structural_baselines_pass32.py` records all feature construction and uses scikit-learn 1.6.1; per-case out-of-fold predictions and folds are in `evidence/structural_baselines_pass32/out_of_fold_predictions.csv`. Inputs are the previously checkpointed model and pass-31 outcomes. The new theorem and scope are integrated directly into the manuscript. The main PDF rebuilt twice (102 pages; supplement unchanged at 15); searched logs show no unresolved citations/references, duplicate labels, overfull boxes, or oversized floats. Structural checks retain 37 historical anchors and no missing referenced figures.

A preregistered common-domain comparison with multiple strong structural baselines and independently validated interventions remains open; the current result does not establish causal internality or dynamic recovery.
