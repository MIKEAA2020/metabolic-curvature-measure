#!/usr/bin/env python3
"""Report the archived eno event-marker threshold sensitivity without overclaim."""
from pathlib import Path
import hashlib
p=Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
s=p.read_text()
old='''The 19 consecutive off-event rows (points 92--110 in the saved table)
sum to $1.336375$ in $D_2$, accounting for essentially all of the
off-event total $1.336379$. This is the sub-threshold segment that
accounts for the remaining off-event curvature mass.'''
new='''The 19 consecutive off-event rows (points 92--110 in the saved table)
sum to $1.336375$ in $D_2$, accounting for essentially all of the
off-event total $1.336379$. Reconstructing event labels from the saved
flux trajectory (without rerunning LPs), while holding the binding
 tolerance at $10^{-7}$, shows this attribution is threshold-sensitive:
at the pre-existing $10^{-5}$ material-support robustness threshold the
total event count remains 20, but the markers shift into the two largest
curvature centers in this block, raising the event-mass fraction to
$0.999996$ and reducing off-event $D_2$ to $8.44\times10^{-5}$. At
$10^{-7}$ the detector gives 21 events but leaves the block off-event
($0.934488$ mass fraction). Thus the event labels are non-nested across
thresholds; the primary off-event block is consistent with an operational
threshold-sensitive marker location, not evidence of a biological event
or threshold-invariant detection.'''
new=new.replace('binding\n tolerance','binding\ntolerance')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='2983df920d7707bacf8f02a6f64c80bdeb87f530cd65bc6785933ae475c7df67'
assert s.count(old)==1
p.write_text(s.replace(old,new))
print('Applied eno marker-threshold sensitivity clarification.')
print('source_sha256='+hashlib.sha256(p.read_bytes()).hexdigest())
