#!/usr/bin/env python3
"""Apply the scoped reconstruction theorem and corrected localized TV bound."""
from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent
source = root / "journal_manuscript_v37_audit_implemented.tex"
text = source.read_text()
expected = "61480c2909de70695c001a87f9d4f9eaa9e37e0e4f28d0a6d0c24c7e6200e5d3"
actual = hashlib.sha256(text.encode()).hexdigest()
if actual != expected:
    raise SystemExit(f"Expected pre-Step-D source {expected}, got {actual}; no write performed")

def replace_span(start_anchor: str, end_anchor: str, fragment: str) -> None:
    global text
    if text.count(start_anchor) != 1 or text.count(end_anchor) != 1:
        raise SystemExit(f"Anchor drift: {start_anchor!r}; no write performed")
    a = text.index(start_anchor)
    b = text.index(end_anchor, a)
    text = text[:a] + fragment + text[b:]

replace_span(
    r"\item \textbf{(No-mass-loss, correct form: $L^1$ reconstruction.)}",
    r"\item \textbf{(Resolution window; quantitative interior estimate.)}",
    (root / "V37_RECONSTRUCTION_THEOREM_ITEM.texfrag").read_text())
replace_span(
    r"\begin{proposition}[Localized cell reconstruction is weakly consistent]",
    r"Combining Proposition~\ref{prop:localized-reconstruction}",
    (root / "V37_LOCALIZED_RECONSTRUCTION.texfrag").read_text())
replace_span(
    r"\subsection{Proof of Theorem~\ref{thm:Bprime}(iv)}",
    r"\section*{Data, Software, and Code Availability}",
    (root / "V37_RECONSTRUCTION_PROOF.texfrag").read_text())
old = r"(machine-verified to $0.0$)"
new = r"by direct algebra"
if text.count(old) != 1:
    raise SystemExit("quadratic exactness wording anchor drift; no write performed")
text = text.replace(old, new)
source.write_text(text)
print("Applied scoped reconstruction/local-TV patch.")
print("source_sha256=" + hashlib.sha256(text.encode()).hexdigest())
