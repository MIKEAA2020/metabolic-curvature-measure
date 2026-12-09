#!/usr/bin/env python3
"""Static and numerical checks for the v37 audit-integrated manuscript."""
from fractions import Fraction
from pathlib import Path
import math
import re

HERE = Path(__file__).resolve().parent
SRC = HERE / "journal_manuscript_v37_audit_integrated.tex"
LOG = HERE / "journal_manuscript_v37_audit_integrated.log"


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


s = SRC.read_text()
checks = {
    "no active mathrsfs": r"\usepackage{mathrsfs}" not in s,
    "microtype expansion disabled": "expansion=false" in s,
    "mean-W1 normalization": r"\sqrt{2/\pi}" in s and "C = 1.99" in s,
    "old GC population constant removed": "C = 2.49" not in s,
    "planar sec-law scope": r"Assume $p=2$ in this proposition" in s,
    "projected flux genericity": r"w^\top d\ne0" in s and r"\pi x=v" in s,
    "Hoffman corollary present": "cor:lex-lipschitz-v37int" in s,
    "C_c^2 mollifier": "C_c^2" in s,
    "local finiteness wording": "locally finite" in s,
    "quadratic exactness repaired": "Homogeneity alone does not" in s,
    "path endpoint accounting": "one-sided stencils" in s,
    "dual lineality quotient": r"\ker S^\top" in s,
    "boundary normal cone": "normal cone" in s,
}
for name, ok in checks.items():
    require(ok, name)

tv_xy = 3 - Fraction(1, 128)
tv_cvx = Fraction(7, 5) - Fraction(1, 128)
require(tv_xy == Fraction(383, 128), "TV xy ratio")
require(tv_cvx == Fraction(891, 640), "TV convex ratio")

source_c = math.pi / 8
correct_c = source_c * math.sqrt(2 / math.pi)
require(abs(correct_c - 0.3133285343288751) < 1e-15, "corrected GC constant")
require(correct_c < source_c, "GC correction lowers constant")

abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", s, re.S)
if abstract:
    text = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^]]*\])?(?:\{([^{}]*)\})?", r"\1", abstract.group(1))
    text = re.sub(r"[${}]", " ", text)
    words = re.findall(r"\b[\w'’.-]+\b", text)
else:
    words = []

log_ok = True
if LOG.exists():
    log = LOG.read_text(errors="replace")
    refs = log.count("LaTeX Warning: Reference")
    cites = log.count("LaTeX Warning: Citation")
    dup = log.count("multiply defined")
    require(refs == 0 and cites == 0 and dup == 0, "clean build log")
else:
    log_ok = False

print("PASS static audit-integration checks")
print("PASS exact TV ratios", tv_xy, tv_cvx)
print("PASS corrected mean-W1 constant", correct_c)
if words:
    label = "PASS" if len(words) < 250 else "NOTE"
    print(label, "abstract words", len(words), "(journal cap 250)")
if log_ok:
    print("PASS clean LaTeX log (0 unresolved refs/citations/duplicate labels)")
else:
    print("NOTE log not present; build not checked")
