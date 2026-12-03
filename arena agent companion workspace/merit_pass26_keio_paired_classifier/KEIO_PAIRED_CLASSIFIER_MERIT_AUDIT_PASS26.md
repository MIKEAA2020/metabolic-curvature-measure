# Direct Keio classifier: paired empirical audit — pass 26

## Question and adjudication

Do the historical direct-Keio held-out results justify a useful classifier claim, and what changes under the corrected medium? The direct Keio arm uses experimental labels, but its features remain model-derived, its class-balanced logistic fit uses a single stratified split, and neither AUC nor a favorable sensitivity establishes deployment performance. The existing limitations are warranted; the manuscript now makes the class imbalance and paired changes explicit without dismissing ranking or sensitivity.

## Independent recomputation from deposited derived rows

`checks/keio_paired_classifier_pass26.py` re-fits the declared E15 procedure using the two archived matched CSVs copied into `evidence/keio_pass26/`. It matches all **362 held-out b-numbers** across the two medium arms and verifies identical test labels. It does not rerun FBA, re-extract Keio data, or validate the original matching and labels.

| Held-out measure | Historical medium | Glucose-only medium |
|---|---:|---:|
| Confusion (TN, FP, FN, TP) | (58, 265, 3, 36) | (196, 127, 6, 33) |
| Accuracy | 0.260 | 0.633 |
| Sensitivity | 0.923 | 0.846 |
| Specificity | 0.180 | 0.607 |
| Balanced accuracy | 0.551 | 0.726 |
| Precision | 0.120 | 0.206 |
| All-nonessential accuracy | 0.892 | 0.892 |

The all-negative comparator has zero sensitivity and balanced accuracy 0.5; it is not an adequate sole measure of utility. Among the 323 nonessential genes, 170 change from false positive to true negative and 32 change in the other direction. Among 39 essential genes, five change from true positive to false negative and two in the other direction. This is a descriptive paired analysis of one fixed split and two fits, not an independently replicated causal estimate or a significance test.

Full-cohort raw-score and held-out fitted-score AUCs use different samples, so the existing full-versus-test numbers cannot be treated as a paired estimate of improvement. On the same test set the recomputed raw-score AUCs are about 0.758 and 0.763. The fitted-probability AUCs differ slightly because finite-precision logistic probabilities can introduce ties; the historical recomputed value rounds to 0.757, consistent with the manuscript. Variation in sub-rounding digits from CSV serialization/library arithmetic does not change the reported three-decimal conclusion.

## Changes and verification

A new manuscript remark records the baseline, balanced accuracy, paired transitions and scope; the benchmark interpretation points to it. Both main LaTeX passes succeeded (99 pages; unchanged supplement 15 pages). Searched logs show no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. The structural audit retains all 37 historical anchors and no missing referenced figures. Prior preprocessing/floor and medium-asymmetry caveats remain in place.

This is a focused derived-record audit, not the independent empirical validation or complete main-manuscript examination. The independent external cohort, full simulation reproduction, sensitivity to splitting and preprocessing, and causal interpretation remain open.

Input SHA-256: historical CSV `afc3f417947b23d4eff2311802c9c471af113fd2bf308f56d18a55d4c7374efd`; glucose-only CSV `395a95d9df2f8bb26dce64996496df04eccb0edbdfa5619802ad630de58d3481`.
