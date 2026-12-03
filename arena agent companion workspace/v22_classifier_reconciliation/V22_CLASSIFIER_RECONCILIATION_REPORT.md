# Classifier reconciliation and interpretation

## Archived procedure and independent row-based reproduction

The pinned `companion_v17/evidence/keio_pass5/o2_limited_keio_probe.py` and `nitrogen_source_keio_probe.py` define E12-convention transitive calibration: x=ln(1+kV); stratified 70/30 train/test split with random_state=42; unscaled one-feature logistic regression, C=1, lbfgs, max_iter=200; AUC from held-out predicted probabilities and MCC from held-out predicted classes. Unlike the separate direct arm, the transitive model uses in-silico essentiality labels, not external Keio phenotypes.

`phosphate_classifier_recheck.py` applies that procedure to all five deposited post-correction pFBA phosphate CSVs, in their stored row order, with scikit-learn 1.6.1 and NumPy 2.3.5. All five AUC/MCC pairs in the main manuscript match to three decimals:

| Model, phosphate bound | n test | AUC | MCC | TN FP FN TP |
|---|---:|---:|---:|---|
| iJO, −0.5 | 411 | 0.987654 | 0.964914 | 319 5 0 87 |
| iJO, −0.25 | 411 | 0.987654 | 0.964914 | 319 5 0 87 |
| iJO, −0.1 | 411 | 0.987654 | 0.951596 | 317 7 0 87 |
| iML, −0.25 | 455 | 0.986450 | 0.903810 | 354 15 0 86 |
| iML, −0.1 | 455 | 0.986450 | 0.903810 | 354 15 0 86 |

All fitted slopes are positive; the script independently checks that pairwise ranking AUC matches classifier AUC, with half weight for exact ties. The exact theorem and proof now appear in the paper. AUC does not measure improvement of ranking by fitting a positive-slope one-score logistic model. MCC can depend on its fitted decision threshold.

`oxygen_nitrogen_classifier_recheck.py` applies the same protocol to ten further available oxygen and nitrogen selected-output conditions; all ten r/AUC/MCC triples match the table to three decimals. This is a check of saved-row aggregation and classification, not a rerun of growth/knockout LPs or of the archived execution environment. Reproducing metrics does not validate substring GPR patches, flux selection or biological phenotype claims. The score and in-silico labels are generated from the same knockout model.

## Split sensitivity

`phosphate_split_sensitivity.py` explores seed 0–99 on the same saved deepest-phosphate rows. AUC min/median/max are 0.9722/0.9877/0.9969 (iJO) and 0.9810/0.9892/0.9973 (iML). MCC min/median/max are 0.8903/0.9323/0.9717 and 0.8869/0.9275/0.9655, respectively. These partitions overlap and are neither independent biological replications nor confidence intervals. The script records seed-42 false-positive gene IDs, KO biomass ranges, and logistic decision thresholds; no claim of individual biological false positives follows from these in-silico labels.

## Integration and open work

The manuscript includes the exact ranking proposition, the arithmetic checks, exploratory split ranges, and the dependence caveat beside the canonical-selection discussion. The historical phosphate prepatch rows, original LP environment and full biological re-adjudication remain open. This work does not reproduce direct-arm statistics or the entire paper's held-out results.

The manuscript was built twice (131 pages; no detected undefined-reference or overfull warnings); the preserved v21 source/PDF and supplement source/PDF hashes verified unchanged. Earlier reports retain their historical findings with follow-up notes.
