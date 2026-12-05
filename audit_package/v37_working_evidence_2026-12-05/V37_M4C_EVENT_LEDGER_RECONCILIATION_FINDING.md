# M4c/V1 event-ledger reconciliation — provenance adjudication

**State: partly adjudicated; joint audit gate remains open.** Inputs are pinned to repository commit `c796b8907a00f36f4e951e5ce749a48ad583b92a`. No manuscript, PDF, release checksum, or freeze file was changed; Dropbox was not accessed.

## New source-level resolution: three data layers, not one combined flux ledger

Inspection of the pinned source scripts resolves why the V1 CSV and AX-8c JSON carry different per-event flux-jump values:

1. **M4c event-census flux field.** `scripts/m4c_regime_dial.py` finds event locations by selected-signature-change bisection. It estimates a vector slope in each chamber by least squares on interior samples, then defines each event flux jump as the difference of adjacent fitted slopes. It writes these vector-jump norms to `download/m4/m4c_cut_events.csv` (`jump_L2`).
2. **V1 (253 solves).** `scripts/deepseek_route_verify.py` reads that M4c CSV into `jump_norm` and writes each imported value unchanged as `jump_L2_flux`. Its 253-solve run computes the Phi/value function, value-slope estimates, and `res_floor`; it does **not** independently compute the eventwise flux-jump vectors in that column. A direct row-by-row check confirms the 12 V1 `jump_L2_flux` numbers exactly equal the 12 M4c `jump_L2` inputs.
3. **AX-8c (55 solves).** `scripts/alexandrov_coupling_verify.py` independently estimates per-event flux slope jumps using one-sided local finite-difference probes around each event, then records L1/L2 norms of the resulting vector differences. This is a different operational estimator from M4c's segmentwise least-squares slopes.

Therefore the earlier contrast was right that these numbers cannot be merged as one same-vector ledger, but the reason is now explicit: V1 inherits its flux field from the M4c event census, whereas AX-8c computes local-probe flux jumps. The 253-solve V1 count is not the number of solves that generated its flux-jump column. `res_floor` belongs with V1's value-slope estimates and is not documented as a flux-vector residual bound.

## Counts that can and cannot be stated

- The stored AX-8c artifact has 12 candidates, one value atom and 11 non-atoms. Among the 11 non-atoms, six have AX-8c local-probe L1 jump `>1e-3`, and five are `<=1e-3`. This is an operational threshold on AX-8c's estimator, not a universal materiality boundary.
- The V1 value-layer record classifies 11 events as non-atoms under its value-slope rule. The V1 CSV's L2 flux values are inherited M4c segment-LS values; they are not flux jumps computed by the V1 253-solve loop.
- The M4c CSV's 11/12 `kinked` marks use its own saved flag (`norm(jump)>1e-6`). If the same numerical cutoff `1e-3` is separately applied to the M4c/V1 inherited L2 norms and the V1 value atom is excluded, 7/11 V1 non-atom rows exceed it and 4/11 do not. This is an L2 threshold on segment-LS values, not the AX-8c L1 threshold.
- Thus **“11 invisible → 6 material flux events” is not a valid same-ledger correction**. A defensible description keeps the value-layer classification, M4c segment-LS event jumps, and AX-8c local-probe flux jumps distinct. No universal 11-vs-6 adjudication follows from comparing those differently defined objects. The 1e-3 AX-8c L1 threshold is explicit but operational. Per-event dual vectors are absent; “dual-only” is not established.

## Numerical replay remains an open issue

`audit_v37_m4c_v1_event_ledger_reconciliation.py` was compiled and run against the pinned AX-8c local-probe method. It completed 55 lexicographic solves using hash-matching model and LP-engine files, but it **failed numerical replication** of stored AX-8c values: maximum eventwise differences were 15,784.34 for L1 flux-jump, 0.006439 for `cT_jump` and `delta_phi_slope`; its one atom was at `t=0.0358291626`, versus stored AX-8c's `t=0.0358285522`. The run's runtime was Python 3.13.18, NumPy 2.3.5, SciPy 1.17.1, and COBRApy 0.30.0; **SciPy's `linprog(method="highs")` actually embeds HiGHS 1.12.0**. The separately installed `highspy` package is version 1.16.0 but is not the backend used by these runs. Git history dates the AX-8c result to commit `3cc5f8a99adc` (2026-09-01 21:51 UTC), the M4c event/V1 CSV refresh to `c6c05d1d63cf` (2026-09-01 21:53 UTC), and the current `requirements-solver.txt` to `2677800c1cde` (2026-12-01 22:20 UTC). The requirements file was added three months after these output artifacts and is not historical environment evidence. No September environment lock or package-version record was found in the pinned tree. Cause remains unestablished; do not treat replay-derived labels or 7/11 threshold count as a corrected result.

The source-level estimator distinction explains why AX-8c and M4c/V1 flux norms are not interchangeable. We also replayed M4c's exact `build()`, `Solver`, and `cut_and_events()` source functions, limiting execution to event census (not the smoothing/dial analysis). This used 285 lex solves and reproduced all 12 stored event coordinates exactly and the 11/12 `>1e-6` kink-flag count. However, eventwise L2 jumps did not reproduce: maximum absolute discrepancy 1884.5843; only 1/12 rows matched within 1e-6. This is a second numerical reproduction failure, now with event coordinates/flags stable but flux jumps highly different. Do not substitute replay jumps for committed values.

A controlled environment comparison narrowed the cause. Keeping Python 3.13.18, NumPy 2.3.5, COBRApy 0.30.0, model, LP-engine source and M4c replay code fixed, changing SciPy from 1.17.1 (bundled HiGHS 1.12.0) to SciPy 1.16.2 (bundled HiGHS 1.8.0) reduced the M4c maximum L2 discrepancy from 1884.5843 to 2.3643. The older-stack run exactly matched all event coordinates and flags and matched 10/12 L2 jumps within 1e-4; two narrow-cluster events remain discrepant. A further check varying NumPy 2.3.2 versus 2.3.5 and COBRApy 0.30.0 versus 0.32.1 under SciPy 1.16.2 left the M4c event-jump outputs unchanged. This strongly implicates the SciPy-bundled HiGHS version as a major source of numerical sensitivity, but it does **not** prove that SciPy 1.16.2/HiGHS 1.8.0 was the historical runtime.

With SciPy 1.16.2/HiGHS 1.8.0, the AX-8c replay's value-slope discrepancy fell from 0.006439 to 2.13e-7 and its atom coordinate matched the stored row after 12-decimal event-coordinate rounding. Yet its local-probe flux jumps still differ substantially (max L1 discrepancy 4094.37, concentrated in three rows). This separates a largely resolved value-layer reproduction from a still-unresolved, solver-sensitive flux-vector reproduction. The current-requirements run used SciPy 1.17.1/HiGHS 1.12.0; the Dec 1 requirements file is not evidence of the September historical environment.

## Artifacts and next tests

- Reconciliation script: `audit_v37_m4c_v1_event_ledger_reconciliation.py`
- Full event rows, source-lineage checks and replay gate: `V37_M4C_V1_EVENT_LEDGER_RECONCILIATION.json`
- Event table: `V37_M4C_V1_EVENT_LEDGER_RECONCILIATION.csv`
- M4c event-only replay: `audit_v37_m4c_segment_ls_replay.py`, base current-stack `V37_M4C_SEGMENT_LS_REPLAY.json`/`.csv` and vectors, plus the SciPy 1.16.2/HiGHS 1.8.0 candidate-sensitivity set `V37_M4C_SEGMENT_LS_REPLAY_scipy1162_np235_cobra0300.{json,csv}` / `V37_M4C_SEGMENT_LS_JUMP_VECTORS_scipy1162_np235_cobra0300.npz`
- AX-8c candidate replay: `V37_M4C_V1_EVENT_LEDGER_RECONCILIATION_scipy1162_np235_cobra0300.{json,csv}`
- Pinned source copies: `external_sources/alexandrov_coupling_verify_c796b.py`, `external_sources/deepseek_route_verify.py_c796b89.py`, `external_sources/m4c_regime_dial.py_c796b89.py`

Next: independently replay M4c's segment-LS event census and confirm all 12 event vectors/norms against its CSV; separately trace and reproduce AX-8c from its historical runtime/environment. Then adjudicate any proposed common materiality count only after defining the estimand, vector construction, norm and threshold. No manuscript integration is authorized yet.
