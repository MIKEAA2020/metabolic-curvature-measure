# Non-forced biomass comparison — pass 31

## Aim

Replace the historical score that knockout forces to zero with a distinct, meaningful *in-model* response: optimized biomass after the same producer-reaction deletions. This is a bounded repair of the model comparison, not a claim to have reconstructed temporal recovery or validated causal internality.

## Reconstruction

Using the checkpointed iJO1366 JSON and the 50 archived benchmark metabolites, an independent sparse LP maximizes the model's core-biomass objective before and after fixing all positive-stoichiometry producer reactions for each target to zero. The rule below 5% of baseline is adopted as a specified severe-growth-loss criterion, not an experimental label. The program retains solver status and feasibility residual for every case and runs both the JSON default medium and the E14 source's declared exchange setup.

- Baseline optimum: approximately 0.98237 in each medium.
- All 50 knockout LPs returned optimal status under each setup; maximum reported mass-balance residual was below 3×10⁻¹¹.
- 23/50 knockout optima fell below 5% of baseline in each setup. The two media give the same binary labels, although some values differ.
- All 23 severe-loss cases had historical positive flags. Five other historical positive flags did not: `g6p_c`, `accoa_c`, `mal__L_c`, `hx2coa_c`, and `dutp_c`. None of the 22 historical negative flags had severe loss.

## Recovered comparison and limits

Against these model-derived severe-loss labels, the two historical binary structural proxies give feature groups with (4 non-severe, 6 severe) and (23 non-severe, 17 severe). The best *in-sample* deterministic classifier using only those two recorded features gets 29/50 correct; the historical flag agrees on 45/50. This is a mathematically sharp description of the given table, not evidence of out-of-sample superiority, causal classification, or superiority to richer structural methods. The groups use the historical outside-domain-as-negative convention. The historical flag and biomass endpoint share the same model and a related intervention, so they are not independent evidence channels. The selected sample and cutoff were not preregistered as a prospective evaluation.

Biomass is a distinct response not algebraically set to zero by the intervention, so this is a substantive noncircular *model outcome*. It is nonetheless a steady-state optimum: it does not measure metabolite concentrations, kinetic recovery, or causal internality. The exact historical model loaded via the source's dynamic download is not known to be byte-identical to this deposited JSON.

## Files and verification

`checks/e14_biomass_response_pass31.py` performs 102 LPs per full run (one baseline plus 50 knockouts, twice) and preserves each status. `evidence/biomass_pass31/producer_knockout_biomass.csv` contains both sets of per-case results; `e14_biomass_response_checks_pass31.txt` records the aggregate checks. The check uses previously checkpointed model and benchmark inputs.

The main manuscript rebuilt in two passes (102 pages; unchanged supplement 15). Searched final logs contain no unresolved references/citations, duplicate labels, overfull boxes or oversized floats. Structural checks retained all 37 historical anchors and found no missing referenced figures. A prospective common-domain benchmark with independent intervention labels and temporal validation remains open.
