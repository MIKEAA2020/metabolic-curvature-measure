# Consistency and zero-baseline pass

## New arithmetic finding: iJO anaerobic endpoint

`archived_supply_label_recheck.py` compares unique gene IDs between deposited glucose-baseline and condition-level plain-FBA rows. The iJO1366 anaerobic endpoint has reported wild-type biomass approximately −9.45e−32 and all 1,367 knockout magnitudes below 1e−9 (maximum 2.276e−13). Nevertheless, applying the archived strict 5%-of-WT comparison to these floating-point values yields 70 nominal essential labels. Raw comparison to the aerobic labels would produce 50 apparent gains and 269 apparent losses. These are not interpretable relative-growth phenotype changes: the baseline is numerically zero, and the threshold comparison is governed by the sign of tiny numerical values. The manuscript previously correctly recognized the zero-baseline degeneracy but did not disclose the 70 nominal labels; it now does both. This inspection is of archived values and is not a proof of exact optimization outcomes.

The same row comparison confirms all five phosphate levels, four non-anaerobic oxygen levels and four ammonium levels have zero archived plain-label flips from their respective baseline. The viable iML anaerobic row has six gains and no losses, and nitrogen substitutions have only losses: 14 and 5 iJO, 15 and 7 iML for arginine and glutamate respectively. Outputs include gene IDs. This verifies row arithmetic, not independent Boolean-GPR correctness or biological validity.

The main text now gives an exact sufficient robustness certificate: with certified wild-type and knockout objective errors δa and δb, positive baseline is certified by a-hat > δa, and the relative-threshold label is certified if |b-hat−α a-hat| > δb+αδa. These are sufficient conditions, not necessary conditions; actual objective-error certificates must be supplied independently. A solver's feasibility tolerance is not automatically such a certificate. `check_relative_growth_certificate.py` checks 200,000 random cases as a sanity test and records the strict-boundary caveat; the proof is analytical.

## Propagated consistency repairs

- Corrected the mistaken description of all six iML anaerobic gains as glycolytic: five are glycolysis/gluconeogenesis-related, the sixth is hemN. The earlier statement assigning all six the same 70–84% aerobic retention was restricted to the five glycolytic genes; hemN is described separately.
- Removed inconsistent assertions that selected FBA correlations uniquely establish a solver rather than biological cause, or that one wild-type flux-variability width is a generally sufficient indicator. Preserved the numerical comparisons and mechanistic hypotheses as such.
- Qualified the iron cross-arm agreement and the 0.14 tolerance heuristic: neither certifies error-free outputs or an exact universal boundary. Scope of supply invariance now explicitly refers to sampled conditions.
- Described near-tie agreement across tested engines without claiming an exact engine-invariant face.

## Supplement review status

A targeted reading covered the kink/transport sign convention and symmetry, two finite L1 examples, seven-map box/contraction assumptions, the finite-envelope/pathwise bounds, and the RAF channel/coend feedback constructions. No changes were made to the supplement in this pass; the two PDFs were rebuilt. This targeted review is not a complete independent proof audit of every supplement theorem or of all cross-references.

## Verification and remaining work

The main PDF built twice, 130 pages, with no detected undefined-reference or overfull warnings; the supplement built twice, 16 pages. Four preserved v21 artifacts passed the recorded SHA-256 checks. The remaining held-out AUC/MCC and full phosphate prepatch ledger remain unreconciled, and numerical LP selection and joint-Boolean M4a require broader study. The whole-paper submission read and full supplement proof audit remain incomplete.

## Later follow-up
The five phosphate held-out AUC/MCC pairs have since been reproduced from the saved pFBA rows using the archived seed-42 protocol; see `V22_CLASSIFIER_RECONCILIATION_REPORT.md`. The full phosphate prepatch ledger remains unreconciled.
