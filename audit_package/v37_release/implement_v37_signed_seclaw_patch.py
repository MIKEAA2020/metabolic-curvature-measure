#!/usr/bin/env python3
"""Apply the signed, mesh-scoped angle-defect theorem to the pinned v37 source."""
from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent
source = root / "journal_manuscript_v37_audit_implemented.tex"
text = source.read_text()
expected = "25a99e8c7026ff08fa7fdda33f6e3f5d2af47307c8441994c4112b867dcff674"
actual = hashlib.sha256(text.encode()).hexdigest()
if actual != expected:
    raise SystemExit(f"Expected pre-Step-1C source {expected}, got {actual}; no write performed")

old_a = r"\begin{proposition}[Two-layer separation and the sec law]"
new_a = (root / "V37_SECLAW_PROPOSITION.texfrag").read_text()
end_a = r"\begin{remark}[Consequences]"
if text.count(old_a) != 1 or text.count(end_a) != 1:
    raise SystemExit("Proposition anchors drifted; no write performed")
a = text.index(old_a)
b = text.index(end_a, a)
text = text[:a] + new_a + text[b:]

old_b = r"\subsection{Proof of Proposition~\ref{prop:seclaw}}"
end_b = r"\subsection{Proof of Proposition~\ref{prop:dichotomy}}"
new_b = (root / "V37_SECLAW_PROOF.texfrag").read_text()
if text.count(old_b) != 1 or text.count(end_b) != 1:
    raise SystemExit("Proof anchors drifted; no write performed")
a = text.index(old_b)
b = text.index(end_b, a)
text = text[:a] + new_b + text[b:]
source.write_text(text)
print("Applied signed sec-law theorem/proof patch.")
print("source_sha256=" + hashlib.sha256(text.encode()).hexdigest())
