#!/usr/bin/env python3
"""Trace scipy.optimize.linprog calls, then run one pinned audit script.

This helper only records inputs/results around SciPy's original linprog call;
it does not alter the objective, constraints, options, or solver result.
"""
from __future__ import annotations

import json
import runpy
import sys
import time
from pathlib import Path

import scipy.optimize


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("usage: trace_linprog.py TRACE.jsonl TARGET_SCRIPT.py")
    trace_path = Path(sys.argv[1]).resolve()
    target_script = Path(sys.argv[2]).resolve()
    if not target_script.is_file():
        raise FileNotFoundError(target_script)
    trace_path.parent.mkdir(parents=True, exist_ok=True)
    original_linprog = scipy.optimize.linprog

    def traced_linprog(*args, **kwargs):
        started = time.perf_counter()
        method = kwargs.get("method", "highs")
        options = kwargs.get("options") or {}
        try:
            result = original_linprog(*args, **kwargs)
        except Exception as exc:
            row = {
                "method": method,
                "options": options,
                "elapsed_seconds": time.perf_counter() - started,
                "exception_type": type(exc).__name__,
                "exception": str(exc),
            }
            with trace_path.open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(row, sort_keys=True) + "\n")
                stream.flush()
            raise
        row = {
            "method": method,
            "options": options,
            "elapsed_seconds": time.perf_counter() - started,
            "status": int(result.status) if result.status is not None else None,
            "success": bool(result.success),
            "message": str(result.message),
            "nit": int(result.nit) if getattr(result, "nit", None) is not None else None,
        }
        with trace_path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()
        return result

    scipy.optimize.linprog = traced_linprog
    sys.argv = [str(target_script)]
    runpy.run_path(str(target_script), run_name="__main__")


if __name__ == "__main__":
    main()
