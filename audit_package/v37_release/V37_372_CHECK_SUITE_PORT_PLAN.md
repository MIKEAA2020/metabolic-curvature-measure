# v37 372-check suite port: first inventory and next gate

## What the repository contains

The repository contains the historical v32 audit program and its result: `legacy_suite_inputs/audit_v32_numbers.py` plus `legacy_suite_inputs/v32_number_audit.json`. That record reports **372/372 PASS** for the historical manuscript pair `journal_manuscript_v22.tex` and `companion_categorical_v15.tex`. The script is 3,789 lines and generates the ledger dynamically (274 syntactic `check(...)` call sites; loops expand the result to 372 rows). This is real historical evidence, but not a v37 run: the script is explicitly hard-coded to v22/v15 source files and version-specific editorial checks.

## What this first port inventory did

`build_v37_372_check_port_inventory.py` produced `V37_372_CHECK_PORT_INVENTORY.csv` (one row for each of the 372 historical records) and a machine-readable summary JSON. Each row preserves the historical ID, claim, artifact, value, status, and note; candidate crosswalk matches are explicitly marked as candidates, not validated links.

- 372 historical records; 372 historical PASS; 0 historical FAIL.
- 6 `V22-*` assertions are explicitly version/round-specific and should not be carried forward as v37 numerical checks.
- 41 rows have a possible artifact-basename match to the current v37 claim crosswalk; each still needs manual claim/version verification.
- 325 rows have no crosswalk candidate and require triage. These counts overlap only as stated: 6 legacy-only + 41 candidate + 325 unmapped = 372.
- **No row in this inventory is marked as a v37 PASS.**

The 41 automated candidates are not a pass/fail mapping. In particular, all v37 numeric values need checking against the current manuscript, not just a same-named artifact. The current structural, targeted, and incremental verifiers remain separate checks, not the 372 suite.

## Frozen scope and run criterion

The focused PRECISE regulon join is now independently rerun from checksummed score and TRN inputs; its row-level join and outputs are included in this package and compared to the archived top-regulon result rows. The historical audit program/report and the first-pass inventory are also copied into the package. See `V37_REGULON_SCORE_JOIN_INPUTS.md` and `V37_REPRODUCIBILITY_FREEZE.md`.

Before claiming a v37 suite result, finish the 372-row triage, designate each row `port/adapt`, `obsolete`, or `not applicable` with a rationale and v37 source/command, implement/execute all applicable checks against the frozen manuscript and inputs, and record actual failures and exclusions. Do not force a 372-check count if checks are legitimately obsolete; report the ported denominator and disposition totals transparently.
