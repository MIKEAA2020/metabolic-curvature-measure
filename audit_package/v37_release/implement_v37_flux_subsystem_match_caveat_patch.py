#!/usr/bin/env python3
"""Report the exploratory matched common-support limitation without overclaim."""
from pathlib import Path
import hashlib
p=Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex');s=p.read_text()
needle='''These cross-gene contrasts are
associational and do not show that transcriptional activation is
caused by the modeled option set.'''
replacement='''These cross-gene contrasts are
associational and do not show that transcriptional activation is
caused by the modeled option set. An exploratory comparison matched
top-quartile and lower-score genes within the modal subsystem of their
associated reactions and two broad bins of the model-derived P0
max-flux feature. Common support was poor: only 19 of the 110
top-quartile genes could be matched, and finer flux bins yielded at
most two pairs. Among the 19 broad-bin pairs, CRP membership was 4/19
versus 2/19; this small, post-hoc comparison has no inferential test or
interval and does not establish flux- or subsystem-independent
enrichment. The regulon and branch-point patterns remain descriptive.'''
assert hashlib.sha256(p.read_bytes()).hexdigest()=='2673fdcb0ba69db6fb493ffb0a559ede0f275024ea548a41b90bba5746f4e766'
assert s.count(needle)==1
p.write_text(s.replace(needle,replacement))
print('Applied matched flux/subsystem common-support caveat.')
print('source_sha256='+hashlib.sha256(p.read_bytes()).hexdigest())
