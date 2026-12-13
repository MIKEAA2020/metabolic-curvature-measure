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
normalized_s = " ".join(s.split())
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
    "quadratic exactness repaired": "Quadratic exactness by periodicity" in s,
    "path endpoint accounting": "only one sampled hat weight" in normalized_s,
    "covered path-event interval includes both centered endpoints": all(x in normalized_s for x in
        ("[t_1,t_{N-1}]", "fully captured by its centered stencil", "one sampled hat weight")),
    "dual lineality quotient": r"\mathcal L=\{(z,0,0):S^\top z=0\}" in s and "pointed quotient" in s,
    "dual-face interior hypothesis": all(x in normalized_s for x in
        ("open ball", "containing $\\theta_v$", "finite optimum", "interior vertex")),
    "dual recession directions killed by the gradient map":
        r"\mathcal T(\operatorname{rec}\overline{\mathcal D}^{*}(\theta_v))=\{0\}" in s,
    "boundary counterexample demonstrates need for interiority": all(x in normalized_s for x in
        ("active slope set at $x=0$", "unbounded ray", "every interior $x>0$")),
    "boundary normal cone scoped": "no finite boundary-atom formula is asserted" in normalized_s,
    "periodic quadratic exactness proof": all(x in s for x in (
        "Quadratic exactness by periodicity", "be symmetric and put",
        "P1 interpolation reproduces affine", "e_h(x+a)=e_h(x)", "D^2q_H=H",
        "distributional derivative of a periodic vector field",
        "Counting each quotient facet orbit once")),
    "PWA one-dimensional TV corollary": "cor:tv-pwa-v37" in s
        and "continuous and piecewise affine with finitely many interior breakpoints" in normalized_s
        and r"\sum_{k=1}^M|J_k|" in s
        and "no two distinct breakpoints can affect a common partition node" in normalized_s
        and "not convergence in the total-variation norm" in normalized_s,
    "value-flux tolerance residual retained": all(x in normalized_s for x in (
        r"D^2\Phi=\sum_r c_rD^2v_r^*+D^2e", r"0\le e(\theta)\le\delta_\mu",
        "A small pointwise bound does not control", "being affine")),
    "shape-regular local TV bound": "h_T" in s
        and "neither neighboring-size comparability nor quasi-uniformity" in normalized_s
        and "bounds the number of facets by" not in s,
    "direct O(h) compact-support KR estimate": "compactly supported flat-norm estimate" in s
        and r"\|\mu_h-\mu\|_{\KR}\le C h|\Omega|" in s,
    "Monge--Ampere atom is subdifferential volume, not normal-fan volume":
        "subdifferential polytope" in s and "atom is the volume of the normal fan" not in s,
    "single-gene concavity scope is reference-anchored":
        "reference-anchored single-gene knockdown axes" in normalized_s
        and "hold every other activity at its reference level $1$ and vary one gene over $[0,1]$" in normalized_s,
}
failed = []
for name, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
    if not ok:
        failed.append(name)
require(not failed, "failed static checks: " + ", ".join(failed))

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
