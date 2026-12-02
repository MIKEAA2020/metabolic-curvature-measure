#!/usr/bin/env python3
"""Point the manuscript's regulon-table provenance row to frozen rerun artifacts."""
from pathlib import Path
p=Path(__file__).with_name('journal_manuscript_v37_audit_implemented.tex')
s=p.read_text()
old=r'Tab.~\ref{tab:regulons} & Top-quartile PRECISE regulon enrichment & \url{scripts/v17_frag_anatomy.tex}; \url{data/precise/data/TRN.csv}; score-join/output crosswalk remains to be frozen \\'
new=r'Tab.~\ref{tab:regulons} & Top-quartile PRECISE regulon enrichment & \url{audit_package/v37_release/audit_v37_regulon_score_join.py}; checksummed score, TRN inputs, and row-level join tables in the v37 release package \\'
if s.count(old)==1:s=s.replace(old,new)
elif s.count(new)==1:pass
else:raise SystemExit(f'Expected one old or new provenance row; old={s.count(old)}, new={s.count(new)}')
p.write_text(s)
print('PASS: regulon table provenance points to reproducible v37 score-to-TRN join.')
