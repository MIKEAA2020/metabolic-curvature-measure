# v22 historical evidence reconstruction

## 1. The 24,282 reported cross-arm comparisons

I retrieved the 17 pairs of historical plain/canonical CSV datasets from repository revision `2a5e4c9217a921efd92fc7a7258d0e1295eab4c2` and independently compared them gene by gene. Each matched pair was checked for non-null and unique gene IDs and identical gene sets before a one-to-one merge. The result is **24,282 matched rows**, zero label differences, and zero knockout-biomass differences greater than the historical threshold `1e−6`. Maximum absolute differences per level are recorded in `reconstruct_oxygen_phosphate_ledger_output.txt`; the largest is approximately `1.40e−7`.

This reproduces the *post-correction archived row comparison*. It does not independently validate either solver arm, show exact numerical equality, certify GPR correctness or prove biological invariance. Unlike a simple multiplication of cohort sizes, this is a comparison of the actual pinned deposited rows. The extracted CSVs and their SHA-256 hashes are preserved in `ledger_evidence/` and `comparison_summary.json`. The reconstruction script does not run the original script's file-writing code.

## 2. Recovery of an actual pre-correction oxygen row

The earlier oxygen sweep exists at commit `bf5e2d4`. For iML anaerobic `b0180`/fabZ, it reports WT growth `0.134109159185196`, KO growth `0.1341091591851922`, label `0`, and a selected score about `0.784983`; the later record has KO growth `0`, label `1`, and score about `352.187838`. Across the 1,516 anaerobic rows, this is the sole label change or biomass change greater than `1e−6` between these snapshots. Twenty-three parsed floating-point values differ bitwise, almost all only at negligible round-trip scale; they are not 23 substantive changes.

This gives an actual before/after record for the oxygen correction, but does not establish the solver's historic failure mechanism. The phosphate data files are introduced in the later phosphate commit and their corresponding raw pre-patch rows have not been recovered from its parent; the full eight-call history remains incompletely reconstructed. The archived iJO phosphate adjudication does separately record a bioH plain solve near WT and a zero FVA maximum, but that diagnostic is not the full original sweep ledger.

## 3. Boolean GPR in the oxygen correction and selection dependence

The archived iML oxygen repair also disables reactions by GPR substring, including the 12 fabZ alternative-gene reactions incorrectly disabled by that rule. A separate pinned-model anaerobic FBA/pFBA reconstruction with proper Boolean rules gives zero fabZ knockout growth at solver precision, matching the over-deleted model in the tested setting. For two-stage pFBA, the selected proper- and substring-rule KO vectors and score agree at the tested tolerances; this does not prove uniqueness or general equivalence.

In **plain** FBA under SciPy 1.17.1 HiGHS, the selected KO flux vectors differ substantially despite the same zero growth: with primal/dual tolerances `1e−7`, selected flux-distance scores against the same WT vector are approximately `3.20×10⁷` (Boolean) and `2.60×10⁷` (substring), and their KO-vector L1 separation is about 10,359. Several fluxes reach the model's 1,000 bound. The proper-GPR selected vector also satisfies the more restrictive substring KO bounds to numerical tolerance (zero violation at `1e−7`, ~1.4e−14 at `1e−9`); both selected vectors satisfy mass balance to the recorded tolerances. This demonstrates strong selected-vertex sensitivity in this implementation. It **does not** establish that the rule change uniquely caused the score difference, that the historical selected scores have been reproduced, or that the large selected fluxes are biological predictions. The two tolerances provide a sensitivity check, not an exact LP certificate.

Details: `anaerobic_boolean_plain_recheck.py`, `anaerobic_boolean_pfba_recheck.py` and their outputs. Pinned model SHA-256 and solver versions are printed. The iML oxygen patch source is `glm_full/data_review/o2_solver_integrity_fix.py`.

## 4. Manuscript integration and Claim E

The manuscript now distinguishes the directly reproduced 17-level row agreement from independent model validation, records the recovered oxygen before/after row and targeted proper-GPR recheck, and does not assert a uniquely established historical solver cause. The Claim E summary table now uses the *declared control-to-loop ratio* rather than substituting the noncommuting-to-loop ratio; the latter is retained as a separate synthetic summary. The table and caption explicitly identify the unmatched controls.

The main PDF was rebuilt successfully, and the v21 manuscript/supplement hashes remain unchanged. These findings improve reproducibility but do not finish the deeper proof audit, original phosphate pre-patch recovery, downstream aggregate recomputation, supplement review, or biological validation. The manuscript remains a research revision, not submission-certified.
