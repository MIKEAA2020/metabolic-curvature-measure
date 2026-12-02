#!/usr/bin/env python3
"""Disclose overlapping TRN/iModulon influence diagnostics and residual dependence caveat."""
from pathlib import Path
import hashlib
p=Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
s=p.read_text()
needle='''The bootstrap resamples operon clusters but
does not absorb regulon, pathway, or other dependence.'''
replacement='''The bootstrap resamples operon clusters but
does not absorb regulon, pathway, or other dependence. Descriptive
leave-one-group-out checks on the same 424 genes keep the correlation
positive when removing each of 31 TRN regulator target sets with at least
eight panel genes ($r=0.169$--$0.414$); the lower endpoint follows
removal of the large RpoD target set (274 panel genes). Removing each of
eight iModulons with at least eight panel genes gives $r=0.370$--$0.403$.
These are overlapping-membership influence checks, not cluster-adjusted
confidence intervals. A graph joining genes that share any TRN or
iModulon membership places 361 of 424 genes in one connected component,
so a simple non-overlapping block bootstrap is not informative. The
operon-cluster intervals may therefore remain optimistic; dependence-aware
uncertainty beyond this descriptive analysis remains unresolved.'''
assert hashlib.sha256(p.read_bytes()).hexdigest()=='bbf7258b827e2525894a9aa15ad5922acdef7923dcc044ba108733be2ab59e96'
assert s.count(needle)==1
p.write_text(s.replace(needle,replacement))
print('Applied TRN/iModulon dependence-influence caveat.')
print('source_sha256='+hashlib.sha256(p.read_bytes()).hexdigest())
