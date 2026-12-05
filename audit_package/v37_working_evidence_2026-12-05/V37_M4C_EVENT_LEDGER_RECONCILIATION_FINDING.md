# M4c/V1 event-ledger reconciliation — replay finding

**State: unresolved; this is evidence work, not manuscript integration.** Inputs are pinned to repository commit `c796b8907a00f36f4e951e5ce749a48ad583b92a`. No manuscript, PDF, release checksum, or freeze file was changed; Dropbox was not accessed.

## What was done

`audit_v37_m4c_v1_event_ledger_reconciliation.py` was compiled and run. It replays the AX-8c per-event probe construction on the pinned iML1515 model and LP engine, and joins the resulting records separately to the pinned AX-8c JSON and V1 value-function CSV/JSON. The run completed 55 lexicographic solves. Model JSON and LP-engine SHA-256 hashes match the copies in the earlier M1 audit; runtime was Python 3.13.18, NumPy 2.3.5, SciPy 1.17.1, COBRApy 0.30.0.

The replay **fails the numerical replication gate**: maximum absolute per-event discrepancies versus pinned AX-8c are 15,784.34 for L1 flux-slope jump, 0.006439 for `cT_jump`, and 0.006439 for `delta_phi_slope`. The one replayed value atom is at `t=0.0358291626`, while the stored AX-8c atom is at `t=0.0358285522`. Thus “55 solves” is not evidence that the historical numerical result was reproduced. The repository's `revision_reproducibility/requirements-solver.txt` lists the same NumPy/SciPy/COBRApy/HiGHS versions as this replay, but it is not linked to the historical AX-8c generation run; matching it does not establish historical environment identity or explain the discrepancy. The cause remains unestablished. Do not report replay-derived event labels as adjudicated.

## Threshold counts and non-merging rule

- Stored AX-8c (55-solve artifact): 1 value atom, 11 non-atoms; among those 11, six have stored L1 flux-slope jump `>1e-3` and five are `<=1e-3`.
- Current replay (same event coordinates and method, but failed numerical reproduction): 1 atom and 11 non-atoms; seven replay non-atoms exceed `1e-3` and four do not. This disagreement itself prevents using the replay as a correction.
- V1 value-function CSV (253-solve artifact): 11 events designated “invisible” under that artifact's value-layer classification. Its `res_floor` accompanies value-slope estimates; no source evidence establishes it as a flux-vector residual bound.
- Matched event coordinates do not make these per-event vectors one ledger. Across the AX-8c and V1 files, values differ substantially; for example at `t=0.0018685913`, AX-8c reports L2 `7.93` while V1 reports `jump_L2_flux` `1875.69`. These must remain separate computation records until the provenance and calculation difference is explained.

Consequently, **“11 invisible → 6 material flux events” is not adjudicated as a same-ledger correction**. The safe statement is only that the stored 55-solve AX-8c artifact has 6/11 non-atoms above the chosen `1e-3` L1 threshold, while the separate 253-solve V1 artifact has its own 11 value-invisible classifications. The threshold is operational, not universal. Per-event dual vectors are absent, so “dual-only” is not established.

## Artifacts and next tests

- Script: `audit_v37_m4c_v1_event_ledger_reconciliation.py`
- Full machine-readable rows and reproduction gate: `V37_M4C_V1_EVENT_LEDGER_RECONCILIATION.json`
- Event table: `V37_M4C_V1_EVENT_LEDGER_RECONCILIATION.csv`

Next: trace the generation provenance of both pinned outputs (including the exact historical Python/NumPy/SciPy/HiGHS/COBRA versions, input hashes, and invocation), then reproduce each from its own source environment. Add checks for all 12 stored event rows and cluster rows, preserve any residual-floor semantics exactly as defined, and only then adjudicate thresholds, counts, and dual-only claims. Joint four-audit gate remains open; no manuscript integration is authorized yet.
