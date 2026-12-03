# Pass 5 audit: benchmark transformations, nitrogen table and selection

## Sources and scope

Repository files were retrieved at commit `c4453495cccb7fc03d3d183e531a92b5fda50eaa`; derived CSV/JSON and scripts are preserved in `evidence/keio_pass5/`, alongside prior E12 inputs in `evidence/keio_pass4/`. `checks/keio_e12_e16_propagation.py` recomputes reported statistics from deposited rows; hashes and results are in `propagation_pass5_regression.txt`. No FBA optimization or raw Keio extraction was rerun. Oxygen/nitrogen script transformations and phosphate/iron/maintenance imports were traced, but their full sweeps were not independently re-evaluated.

## 1. E12 and E16 use different feature definitions

The pinned E12 original and corrected scripts use `ln(1+kV)` for Pearson association and logistic inputs, and raw `kV` for Spearman; logistic split is stratified 70/30, seed 42, unbalanced. E15 and E16 direct arms use `log10(max(1,kV))`, stratified 70/30 seed 20260830, balanced logistic fit. The nitrogen and oxygen functions make the same transitive/direct distinction; phosphate, iron and ATPM scripts import the nitrogen functions. This propagates the actual definition to the manuscript rather than implying that all quoted `log kV` are the same quantity. Scale and unit conventions remain material.

From E12 CSVs the Pearson values are 0.369537 and 0.603445 and held-out confusion matrices are (307,17,21,66) and (318,6,10,77), in the manuscript's TN,FP,FN,TP order. E16 matched historical/corrected CSVs join one-to-one on all 1,331 b-numbers, including six unknown calls; zero matched labels change. On 1,325 binary records, full-cohort raw-score AUCs are 0.427786 and 0.812783. The corrected-medium held-out fitted-probability AUC is 0.711215, not 0.812783. The historical fitted coefficient is negative; its held-out probability AUC 0.558824 is therefore not the same ranking as the full-cohort raw-score AUC 0.427786. These figures are not independent-cohort validation.

## 2. Incorrectly paired nitrogen table rows

Recomputed from the archived gene-level plain sweep and cross-checked the deposited JSON:

| iJO1366 condition | plain Pearson | pFBA Pearson |
|---|---:|---:|
| ammonium -5 | +0.078946 | +0.922426 |
| ammonium -2.5 | -0.122005 | +0.914864 |
| glutamate -10 | +0.213441 | +0.871813 |

The earlier table put +0.079 beside ammonium -2.5 and -0.122 beside glutamate -10. Separate deposited pFBA CSVs reproduce the latter two pFBA values. The table has been corrected; we did not add the omitted -5 row. The earlier claim that every selected supply-axis row has r ≥ 0.843 is contradicted by its own iJO1366 iron row r = 0.800, so the bound is corrected to 0.800 for the displayed sampled rows.

## 3. Selection, identifiability and finite sweeps

Parsimonious FBA can itself have multiple optimal flux vectors; a single zero FVA width (e.g. PGI) does not prove uniqueness of the full vector. Agreement between two numerical engines is evidence, not an exact certificate. The manuscript now retains the conditional results and reported experiments but removes claims that these observations prove arbitrary-medium invariance, solver-independent selection, or unique full-vector optima. Added a proof: for a nonempty bounded exact polytope, an absolutely continuously sampled linear tie-break has a unique minimizer almost surely. It does not guarantee uniqueness for a particular seed or stability at finite numerical tolerances. `checks/lexicographic_tie_break.py` tests the generic square case and explicitly gives fixed-weight and single-coordinate counterexamples; numerical tests are not the proof.

## Build and remaining work

Full pdflatex → BibTeX → pdflatex ×2 build succeeded: 82 pages, no undefined references/citations, duplicate labels, overfull boxes or float-too-large warnings. Source SHA-256 `68105395bd5ec8857c3a64e0c760fd0a861de02c22a2a0512454ede3688379a3`. The installed TeX packages were restored for this sandbox; they need not persist across turns. Historical physics/Keio sweeps, other rows, solver claims, wall orientation/sampling, and broad semantic self-reference propagation still need auditing. The manuscript remains not submission-ready.
