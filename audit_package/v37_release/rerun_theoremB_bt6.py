#!/usr/bin/env python3
"""Rerun pinned BT6 generic-mesh audit and compare with retained result JSON.

Only the original script's hard-coded output directory is redirected in-memory;
all numerical code is otherwise byte-identical to the pinned source.
"""
from pathlib import Path
import hashlib, json

HERE = Path(__file__).resolve().parent
source = HERE / "reconstruction_audit_inputs/theoremB_stress_test.py"
result_path = HERE / "reconstruction_audit_inputs/bt_results.json"
expected_source = "3d732034a0d5c8fa836f888935cb46704af2a5107bcaacd9eaaae4605393842e"
expected_results = "350374310cded8e118640e2c06ef7bc01bc6ab5b04a0b2b7bf129324b89ea88d"
source_text = source.read_text()
result_bytes = result_path.read_bytes()
if hashlib.sha256(source.read_bytes()).hexdigest() != expected_source:
    raise SystemExit("Pinned theoremB stress-test source hash mismatch")
if hashlib.sha256(result_bytes).hexdigest() != expected_results:
    raise SystemExit("Pinned theoremB result JSON hash mismatch")
old = 'OUT = "/home/z/my-project/download/theoremB_stress"'
if source_text.count(old) != 1:
    raise SystemExit("Expected output-path constant not uniquely found")
source_text = source_text.replace(old, f'OUT = {str(HERE / "reconstruction_audit_inputs")!r}')
ns = {"__name__": "pinned_theoremB_bt6", "__file__": str(source)}
exec(compile(source_text, str(source), "exec"), ns)
ns["bt6"]()
observed = ns["R"]["batteries"]["BT6_generic"]
archived = json.loads(result_bytes)["batteries"]["BT6_generic"]
checks = []
for family in ("aligned", "jittered_0.22h"):
    got, want = observed[family]["rows"], archived[family]["rows"]
    if len(got) != len(want):
        raise SystemExit(f"{family}: row count changed")
    for a, b in zip(got, want):
        ok = a["n"] == b["n"] and abs(a["TV_ratio_entry"]-b["TV_ratio_entry"]) < 1e-11
        checks.append(ok)
        if not ok:
            raise SystemExit(f"{family}, n={a['n']}: ratio mismatch")
print(f"PASS: rerun matches archived BT6 entrywise-TV ratios ({sum(checks)}/{len(checks)} rows)")
for family in ("aligned", "jittered_0.22h"):
    vals = [r["TV_ratio_entry"] for r in observed[family]["rows"]]
    print(f"{family}: n=16..256, ratios={min(vals):.6f}..{max(vals):.6f}; n=256={vals[-1]:.6f}")
print("norm=entrywise matrix-atom L1; denominator=1201x1201 grid quadrature for integral of entrywise |D2u|")
