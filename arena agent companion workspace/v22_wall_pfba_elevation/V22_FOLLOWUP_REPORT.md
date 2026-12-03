# v22 follow-up: theorem elevation, phosphate pFBA and figure corrections

This is a continuation of v22, not a declaration that the paper is ready for submission. v21 and the original figures remain preserved. The v22 manuscript and PDF were updated in place; the earlier v22 checkpoint was backed up as commit `af09d056535af493545b38942b35016d9dabd6c0` before this follow-up.

## Mathematical elevation

1. Added a finite-witness result for a possibly infinite RAF: if its nonfood closure is finite and every reaction has finite reactants, each finite reaction subset lies in a finite RAF, hence the original RAF is the union of finite RAFs. The proof chooses finite derivation witnesses for the finite nonfood closure. The infinite catalytic-chain counterexample explains why the hypothesis cannot simply be dropped. This is a sufficient condition, not a claimed necessary characterization or a claim of literature novelty.
2. Added a sharper normalized-postselection bound `(L+S)/q`, where `S` controls variation of the success probability separately from the numerator's Lipschitz constant `L`. Constant success gives `L/q`; the earlier `2L/q` follows from `S≤L`. Strict contraction follows if `L+S<q`. This does not assume variable-success feedback has constant success.

The new arguments were checked directly and tested on finite randomized examples in `check_v22_followup.py`. Random tests do not prove the theorems; the manuscript gives proofs and they remain candidates for independent expert review.

## Boolean-GPR two-stage pFBA

`phosphate_boolean_pfba_recheck.py` reconstructs the pinned iJO1366 and iML1515 phosphate −0.1 model/medium, first maximizing biomass and then minimizing split-flux L1 at that optimum with SciPy 1.17.1 HiGHS. It compares proper Boolean GPR knockout and the archive's substring knockouts at primal and dual tolerances 1e−7 and 1e−9. Dense and sparse reconstructions agree for these outputs. The score is the sum of squared selected wild-type-to-knockout flux differences above the archived 1e−6 mask; it depends on selection.

For fabZ, both model reconstructions return zero growth at solver precision under proper GPR and under substring knockout. In this specific implementation, the selected pFBA knockout flux vectors agree to about 6×10−14 in L1 despite the substring rule disabling 12 extra reactions, and the selected scores agree to numerical precision. This does not make the GPR implementation correct or prove agreement for other conditions, selectors or plain-FBA vertices.

| Model | Recomputed pFBA score | Archived reported score | Result |
|---|---:|---:|---|
| iJO1366 | 164.975322 | 164.975322 | agrees at shown precision |
| iML1515 | 253.499104 | 253.5509 | differs by about 0.0518 |

The three targeted genes within each model give the same selected pFBA score in these runs. The iML difference is **not explained** by changing the GPR rule in this rerun, nor does it establish that either output is invalid: solver/version/reference-vertex selection or an unrecovered setup difference are possibilities, not findings. Small residuals and objective gaps are recorded in the outputs; no uniqueness or exact optimality certificate is claimed. The source archive provides the historical number, not all data required here to identify its cause. The manuscript now reports this discrepancy rather than asserting exact reconciliation.

## Figures

Reproduced the historical A–E and heavy-tail calculations from the preserved source scripts and generated separately named relabeled plots. The rerun CSVs match their respective archived CSVs row-for-row; the numerical data and stochastic seeds were not changed. The figure labels no longer call the in-sample A fit held-out, equate its predictor to the typed κ, call every test confirmed, or describe D's trace-derived Euler-product statistic as a rotation angle. C1's horizontal coefficient target was removed because a coefficient is not a horizontal phase value. The stress plot uses a descriptive error-threshold label. Neither replot converts the historical calculations into validation, and unmatched E controls remain unmatched. Original PNGs and historical scripts remain intact.

## Verification and remaining work

The revised 127-page PDF built successfully with bibliography; the final build has no undefined-reference/citation or overfull-box warnings (hyperref bookmark-string warnings remain). V21 manuscript and supplement TeX/PDF hashes still match the pre-audit snapshot. No full proof certification or complete numerical audit is implied.

Still outstanding: trace the iML score difference and obtain prepatch rows if available; investigate plain-FBA and downstream aggregates; complete ordered wall proof review and connection/LP/application intertwiners; reconcile supplement and remaining figure-internal claims; review full-manuscript wording and literature/journal fit. Avoid describing a successful LP recheck or plot rerun as biological validation.
