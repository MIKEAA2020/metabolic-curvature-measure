#!/usr/bin/env python3
"""Scope KR convergence locally and make the finite-difference identity endpoint-complete."""
from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent
source = root / "journal_manuscript_v37_audit_implemented.tex"
text = source.read_text()
expected = "1d9ec3bc4e93fa3e341c9c0d47479fcd48c9cffe8036866b26a6bb225728b84a"
actual = hashlib.sha256(text.encode()).hexdigest()
if actual != expected:
    raise SystemExit(f"Expected pre-Step-G source {expected}, got {actual}; no write performed")

def replace_span(start: str, end: str, fragment: str) -> None:
    global text
    if text.count(start) != 1 or text.count(end) != 1:
        raise SystemExit(f"Anchor drift: {start!r}; no write performed")
    a, b = text.index(start), text.index(end, text.index(start))
    text = text[:a] + fragment + text[b:]

replace_span(r"\item \textbf{(Weak convergence.)}",
             r"\item \textbf{(Total variation: the exact statement.)}",
             (root / "V37_KR_THEOREM_ITEM.texfrag").read_text())
replace_span(r"\emph{(ii).} For $\varphi", r"\emph{(iii).}",
             (root / "V37_KR_PROOF.texfrag").read_text())
old = r'''$u \in C^2(\Omega; \RR^m)$, $\{\mathcal{T}_h\}$ is a shape-regular family
of conforming triangulations with mesh size'''
new = r'''$u \in C^2(\Omega; \RR^m)$, $\{\mathcal{T}_h\}$ is a shape-regular,
quasi-uniform family of conforming triangulations with mesh size'''
if text.count(old) != 1: raise SystemExit("mesh assumption anchor drift")
text=text.replace(old,new)
old = r'''$\sup_h \|\mu_h\|_{\TV} \le C\,|u|_{C^2}|\Omega|$ (under
      quasi-uniformity) and'''
new = r'''$\sup_h \|\mu_h\|_{\TV} \le C\,|u|_{C^2}|\Omega|$ and'''
if text.count(old) != 1: raise SystemExit("TV bound anchor drift")
text=text.replace(old,new)
old = r'''For a scalar reaction trajectory $f(t)=v_r^*(\theta(t))$ sampled on
a uniform mesh of step $h$, if every interior slope-change event is
resolved and the affected second-difference stencils do not overlap,
then'''
new = r'''For a scalar reaction trajectory $f(t)=v_r^*(\theta(t))$ sampled on
a uniform mesh $t_0,\ldots,t_N$ of step $h$, count only slope-change
events lying in $[t_1,t_{N-1}]$, so each counted event has both
neighboring stencils present. Events in the endpoint cells are excluded
unless one ghost sample is added beyond each endpoint. If each counted
event is resolved, the path is affine between listed events, and the
affected second-difference stencils do not overlap, then'''
if text.count(old) != 1: raise SystemExit("finite-difference hypothesis anchor drift")
text=text.replace(old,new)
text=text.replace('This\nproves the formula under the stated resolution condition. \\qed',
                  'This\nproves the formula under the stated resolution and endpoint-completeness\nconditions. \\qed')
source.write_text(text)
print("Applied local KR and endpoint-completeness patch.")
print("source_sha256=" + hashlib.sha256(text.encode()).hexdigest())
