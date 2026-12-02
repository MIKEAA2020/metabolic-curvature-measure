#!/usr/bin/env python3
"""Add transparent, explicitly exploratory M3D response-construction audit."""
from pathlib import Path
import hashlib
p=Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
s=p.read_text()
needle='''These sensitivities support a positive within-panel association at the
operon level, but do not account for dependence across regulons or
pathways. Baseline-expression adjustment does not control for growth
response or all network covariates.'''
replacement='''These sensitivities support a positive within-panel association at the
operon level, but do not account for dependence across regulons or
pathways. Baseline-expression adjustment does not control for growth
response or all network covariates.

\\paragraph{Response-construction sensitivity.} The stationary-exhaustion
response is the maximum absolute contrast across four time points
(T135, T330, T480, and T720); each condition mean uses two chips and is
compared with the same five-chip glucose-reference mean. All 424
score-positive genes have all four contrasts, and an audit of the
processed probe-to-locus matrix reproduces the stored maximum to below
$9\\times10^{-16}$. On the same genes, replacing the maximum by the mean
or median of the four absolute contrasts gives $r=+0.355$ (operon-cluster
bootstrap 95\\% interval $[0.239,0.466]$) and $r=+0.362$
($[0.249,0.475]$), respectively; the signed T720 contrast gives
$r=-0.277$ ($[-0.399,-0.146]$). These are post-hoc construction
sensitivities, not prespecified confirmatory outcomes or a new
multiplicity-controlled family. The magnitude association therefore
persists under simple average/median aggregation, while the signed
terminal association shows that absolute response magnitude discards
time-specific direction. The bootstrap resamples operon clusters but
does not absorb regulon, pathway, or other dependence.'''
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b9002a5856a62385c9ad14670db09d4ebb319c96cae58304abe0edce27c142d6'
assert s.count(needle)==1
p.write_text(s.replace(needle,replacement))
print('Applied M3D response-construction sensitivity text.')
print('source_sha256='+hashlib.sha256(p.read_bytes()).hexdigest())
