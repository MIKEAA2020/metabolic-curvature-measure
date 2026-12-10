#!/usr/bin/env python3
"""Genome-wide single-gene-KO numerical selector uniqueness screen (E).

Uses the definitions in screen_lex_uniqueness.py (same lex selector,
same optimal-face test, same tolerance sweep). Parallel over genes.
This is numerical HiGHS screening, not exact certification.
"""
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
OUT = HERE / "genome_wide_screen_v51.json"
JSONL = HERE / "genome_wide_screen_v51.jsonl"
MODEL = HERE.parent.parent / "companion_v50_release" / "companion_v41" / "metabolic_loop" / "model_data" / "iML1515.json"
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
        unique = (None if dt.get("status") != "optimal"
                  else (not dt.get("nonzero_direction", True)))
        return {"ko": ko, "status": "ok", "mu": base["mu"],
                "s2": base["s2"],
                "biomass_selected": float(base["v"][NS["bio"]]),
                "direction_test": dt,
                "numerically_unique_stage3": unique,
                "tolerance_stability": tol_rows,
                "seconds": time.time() - t0}
    except Exception as exc:
        return {"ko": ko, "status": "error", "error": str(exc),
                "trace": traceback.format_exc(),
                "seconds": time.time() - t0}


def main():
    genes = [g["id"] for g in json.loads(MODEL.read_text())["genes"]]
    tasks = [[]] + [[g] for g in genes]
    print("tasks", len(tasks), flush=True)
    t0 = time.time()
    rows = []
    with JSONL.open("w") as jf, mp.Pool(processes=4, initializer=init) as pool:
        for i, row in enumerate(pool.imap_unordered(screen, tasks, chunksize=4), 1):
            rows.append(row)
            jf.write(json.dumps(row) + "\n"); jf.flush()
            if i % 25 == 0 or i == len(tasks):
                ok = sum(r.get("status") == "ok" for r in rows)
                uniq = sum(r.get("numerically_unique_stage3") is True for r in rows)
                nonuniq = sum(r.get("numerically_unique_stage3") is False for r in rows)
                incon = sum(r.get("numerically_unique_stage3") is None
                            and r.get("status") == "ok" for r in rows)
                print(f"progress {i}/{len(tasks)} ok={ok} unique={uniq} "
                      f"nonunique={nonuniq} inconclusive={incon} "
                      f"elapsed={time.time()-t0:.0f}s", flush=True)
    summary = {
        "description": ("Genome-wide single-gene-KO numerical stage-3 selector "
                        "uniqueness/tolerance screening; not exact."),
        "n_tasks": len(tasks),
        "elapsed_s": time.time() - t0,
        "counts": {
            "ok": sum(r.get("status") == "ok" for r in rows),
            "unique": sum(r.get("numerically_unique_stage3") is True for r in rows),
            "nonunique": sum(r.get("numerically_unique_stage3") is False for r in rows),
            "inconclusive": sum(r.get("numerically_unique_stage3") is None
                                and r.get("status") == "ok" for r in rows),
            "lex_infeasible": sum(r.get("status") == "lex infeasible" for r in rows),
            "errors": sum(r.get("status") == "error" for r in rows),
        },
        "rows": rows,
    }
    OUT.write_text(json.dumps(summary, indent=2) + "\n")
    print("DONE", summary["counts"], "elapsed", round(time.time() - t0), flush=True)


if __name__ == "__main__":
    main()