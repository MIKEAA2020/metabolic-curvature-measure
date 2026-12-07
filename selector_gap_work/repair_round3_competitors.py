"""Rationally reconstruct round-three joint endpoints; exact feasibility is
checked independently by verify_direct_selector_lp.py.
"""
from pathlib import Path
import json, sys, time
import numpy as np

WORK = Path(__file__).resolve().parent
ROOT = WORK.parent / "companion_v41"
source_path = ROOT / "selected_repair/search_repair.py"
source = source_path.read_text().split("\nif __name__=='__main__':")[0]
namespace = {"__file__": str(source_path)}
exec(compile(source, str(source_path), "exec"), namespace)
rows = []
for candidate_path in sorted(WORK.glob("round3_candidate_*.npz")):
    data = np.load(candidate_path)
    key = candidate_path.name[len("round3_candidate_"):].split("_iter")[0]
    for variant in ("joint", "extreme"):
        namespace["stored"] = {key: [None, None, data[variant]]}
        start = time.time()
        try:
            record = namespace["one"](key, 2)
        except Exception as exc:
            record = {"key": key, "stage": 2, "status": repr(exc)}
        record["candidate_file"] = candidate_path.name
        record["candidate_variant"] = variant
        rows.append(record)
        print(json.dumps({k: v for k, v in record.items() if k != "nonzero_fluxes"}),
              "seconds", round(time.time() - start, 2), flush=True)
        (WORK / "round3_repaired_competitors.json").write_text(
            json.dumps(rows, indent=2) + "\n"
        )
print("Candidate reconstruction only; exact model verification is still required.")
