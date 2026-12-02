#!/usr/bin/env python3
"""Replace the invalid dual-vertex step by a lineality-safe projection proof."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
source=root/'journal_manuscript_v37_audit_implemented.tex'
text=source.read_text();expected='af768400d342ca2b016067adeaeb5c3b4e6ccb94a9ee734e7a2bc0cc4a216ca4'
actual=hashlib.sha256(text.encode()).hexdigest()
if actual!=expected: raise SystemExit(f'Expected pre-value-proof source {expected}, got {actual}; no write performed')
start=r'\subsection{Proof of Proposition~\ref{prop:alex}}'
end=r'\subsection{Proof of Proposition~\ref{prop:twolayer}}'
if text.count(start)!=1 or text.count(end)!=1: raise SystemExit('Proof anchors drifted; no write performed')
a=text.index(start);b=text.index(end,a)
text=text[:a]+(root/'V37_VALUE_FUNCTION_PROOF.texfrag').read_text()+text[b:]
source.write_text(text)
print('Applied lineality-safe dual projection proof.')
print('source_sha256='+hashlib.sha256(text.encode()).hexdigest())
