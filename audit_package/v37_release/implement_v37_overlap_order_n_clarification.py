#!/usr/bin/env python3
"""Clarify the pair count for the separate footprint-overlap/order test."""
from pathlib import Path
import hashlib
p=Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
s=p.read_text()
expected='''Active-set footprint overlap did not show the same association with
order asymmetry ($\\rho = 0.07$, $p = 0.3755$, BH $q = 0.3755$),
although footprint overlap
was associated with epistasis magnitude ($\\rho_S = 0.865$).'''
replacement='''Across all 160 genotype pairs, active-set footprint overlap did not show
the same association with order asymmetry ($\\rho = 0.07$,
$p = 0.3755$, BH $q = 0.3755$), although footprint overlap was
associated with epistasis magnitude ($\\rho_S = 0.865$).'''
assert hashlib.sha256(p.read_bytes()).hexdigest() == '702dfa4f4b1ce86c40bdee432dd382e763d809897b1940e96bac06276da735dc'
assert s.count(expected)==1
p.write_text(s.replace(expected,replacement))
print('clarified n=160 for overlap/order test')
print('source_sha256='+hashlib.sha256(p.read_bytes()).hexdigest())
