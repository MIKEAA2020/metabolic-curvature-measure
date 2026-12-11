#!/usr/bin/env python3
"""Genome-wide single-gene-KO search for numerical alternate witnesses (E).

Uses the definitions in screen_lex_uniqueness.py (same lex selector,
two-probe test of the numerical stage-3 face, same tolerance sweep).
Parallel over genes. Failure to find an alternate is not uniqueness;
this is numerical HiGHS screening, not exact certification.
"""
import argparse
import json
import os
import time
import traceback
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import multiprocessing as mp

HERE = Path(__file__).resolve().parent
SRC = HERE / "screen_lex_uniqueness.py"
DEFAULT_OUTPUT_PREFIX = HERE / "genome_wide_screen_v51"
REPO_ROOT = HERE.parent.parent
BASE41_CANDIDATES = (REPO_ROOT / "companion_v41",
                     REPO_ROOT / "companion_v50_release" / "companion_v41")
BASE41 = next((p for p in BASE41_CANDIDATES
               if (p / "metabolic_loop" / "model_data" / "iML1515.json").is_file()), None)
if BASE41 is None:
    raise FileNotFoundError("Could not locate companion_v41 model data from " + str(REPO_ROOT))
MODEL = BASE41 / "metabolic_loop" / "model_data" / "iML1515.json"
NS = None


def init():
    global NS
    src = SRC.read_text()
    NS = {"__file__": str(SRC)}
    exec(compile(src.split("\ninstances =")[0], "screen_defs", "exec"), NS)


def screen(ko):
    t0 = time.time()
    try:
        lb, ub = NS["bounds_for"](ko)
        base = NS["lex_solve"](lb, ub)
        if base is None:
            return {"ko": ko, "status": "lex infeasible",
                    "seconds": time.time() - t0}
        dt = NS["direction_test"](base, lb, ub)
        tol_rows = []
        for scale in (10.0, 100.0, 1000.0):
            alt = NS["lex_solve"](lb, ub, mu_tol=1e-9 * scale,
                                  pin_rel=1e-9 * scale)
            if alt is None:
                tol_rows.append({"scale": scale, "status": "infeasible"})
            else:
                tol_rows.append({
                    "scale": scale,
                    "l1_change_vs_base": float(NS["np"].sum(NS["np"].abs(alt["v"] - base["v"]))),
                    "max_abs_change": float(NS["np"].max(NS["np"].abs(alt["v"] - base["v"])))})
        alternate_found = (None if dt.get("status") != "optimal"
                           else bool(dt.get("nonzero_direction", True)))
        return {"ko": ko, "status": "ok", "mu": base["mu"],
                "s2": base["s2"],
                "biomass_selected": float(base["v"][NS["bio"]]),
                "direction_test": dt,
                "alternate_witness_found_in_two_probes": alternate_found,
                "no_alternate_found_in_two_probes": (
                    None if alternate_found is None else not alternate_found),
                "probe_threshold_l1": 1e-6,
                "tolerance_stability": tol_rows,
                "seconds": time.time() - t0}
    except Exception as exc:
        return {"ko": ko, "status": "error", "error": str(exc),
                "trace": traceback.format_exc(),
                "seconds": time.time() - t0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX,
        help=("output path prefix; writes PREFIX.jsonl during the run and "
              "PREFIX.json on completion (default: %(default)s)"))
    args = parser.parse_args()
    output_prefix = args.output_prefix
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    out_path = output_prefix.with_suffix(".json")
    jsonl_path = output_prefix.with_suffix(".jsonl")

    genes = [g["id"] for g in json.loads(MODEL.read_text())["genes"]]
    tasks = [[]] + [[g] for g in genes]
    print("tasks", len(tasks), flush=True)
    print("output_prefix", output_prefix, flush=True)
    t0 = time.time()
    rows = []
    with jsonl_path.open("w") as jf, mp.Pool(processes=4, initializer=init) as pool:
        for i, row in enumerate(pool.imap_unordered(screen, tasks, chunksize=4), 1):
            rows.append(row)
            jf.write(json.dumps(row) + "\n"); jf.flush()
            if i % 25 == 0 or i == len(tasks):
                ok = sum(r.get("status") == "ok" for r in rows)
                no_alt = sum(r.get("no_alternate_found_in_two_probes") is True for r in rows)
                witness = sum(r.get("alternate_witness_found_in_two_probes") is True for r in rows)
                incon = sum(r.get("alternate_witness_found_in_two_probes") is None
                            and r.get("status") == "ok" for r in rows)
                print(f"progress {i}/{len(tasks)} ok={ok} "
                      f"no_alternate_found_in_two_probes={no_alt} "
                      f"witness_found={witness} inconclusive={incon} "
                      f"elapsed={time.time()-t0:.0f}s", flush=True)
    summary = {
        "description": ("Genome-wide single-gene-KO two-probe search for numerical "
                        "alternate witnesses on the stage-3 face, plus tolerance "
                        "sensitivity; absence of a witness is not uniqueness; not exact."),
        "n_tasks": len(tasks),
        "elapsed_s": time.time() - t0,
        "counts": {
            "ok": sum(r.get("status") == "ok" for r in rows),
            "no_alternate_found_in_two_probes": sum(
                r.get("no_alternate_found_in_two_probes") is True for r in rows),
            "alternate_witness_found_in_two_probes": sum(
                r.get("alternate_witness_found_in_two_probes") is True for r in rows),
            "inconclusive": sum(r.get("alternate_witness_found_in_two_probes") is None
                                and r.get("status") == "ok" for r in rows),
            "lex_infeasible": sum(r.get("status") == "lex infeasible" for r in rows),
            "errors": sum(r.get("status") == "error" for r in rows),
        },
        "rows": rows,
    }
    out_path.write_text(json.dumps(summary, indent=2) + "\n")
    print("DONE", summary["counts"], "elapsed", round(time.time() - t0), flush=True)


if __name__ == "__main__":
    main()