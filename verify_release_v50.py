#!/usr/bin/env python3
"""Lightweight v50 release-identity and claim-scope checks."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "companion_v50"
MAIN = SRC / "companion_categorical_v50.tex"
BIB = SRC / "companion_refs_v50.bib"
SUPP = SRC / "illustrative_supplement.tex"
TRACK = ROOT / "selector_gap_work/verified_v49_global_tracking.json"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


main = MAIN.read_text()
require("\\bibliography{companion_refs_v50}" in main,
        "main bibliography identity")
require("not the present v50 revision" in main,
        "availability version identity")
require("Research checkpoint (v50" in main, "checkpoint identity")
require("D_\\varphi(\\mathrm{dist}_D(R)" not in main,
        "stale ill-typed RAF residual")
require("$U_\\Delta<0$" in main and "$L_\\Delta\\ge0$" in main,
        "strict low-growth boundary convention")
require("un-adjudicated numerical summaries" in main,
        "historical aggregate adjudication scope")
require("companion_categorical_v50.tex" in BIB.read_text(),
        "bibliography header source identity")
require("Accompanying the v50 companion manuscript" in SUPP.read_text(),
        "supplement version identity")

abstract = re.search(r"\\textbf\{Abstract\.\}(.*?)\\par", main, re.S).group(1)
prose = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^]]*\])?(?:\{([^{}]*)\})?",
               r"\1", abstract)
prose = re.sub(r"[${}]", " ", prose)
words = re.findall(r"\b[\w’'–-]+\b", prose)
require(len(words) < 250, f"abstract has {len(words)} prose words")

for match in re.finditer(r"^\\input\{([^}]+)\}", main, re.M):
    require((SRC / f"{match.group(1)}.tex").is_file(),
            f"missing input {match.group(1)}.tex")

track = json.loads(TRACK.read_text())
require(track["status"] == "PASS", "v49 tracking certificate")
require(track["tracked_difference_upper"] ==
        "-286696402177/1000000000000000", "tracked exact bound")
require(track["K_min"] == 5, "tracking gain threshold")

print(f"PASS v50 release identity and {len(words)}-word abstract")
print("PASS all main-source inputs present")
print("PASS exact tracking certificate", track["tracked_difference_upper"])
