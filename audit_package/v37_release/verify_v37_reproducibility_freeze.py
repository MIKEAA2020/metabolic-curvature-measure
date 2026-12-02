#!/usr/bin/env python3
"""Verify this increment's bounded checksum freeze and status invariants."""
from pathlib import Path
import hashlib,json,csv
R=Path(__file__).resolve().parent
checks=[]
def ck(name,ok,detail=''):checks.append((name,bool(ok),detail))
for line in (R/'V37_REPRODUCIBILITY_FREEZE.sha256').read_text().splitlines():
 digest,rel=line.split('  ',1);p=R/rel
 ck('SHA-256 '+rel,p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==digest)
J=json.loads((R/'V37_372_CHECK_PORT_INVENTORY.json').read_text())
ck('Legacy baseline is historical 372/372',J['historical_checks']==372 and J['historical_pass']==372 and J['historical_fail']==0)
ck('No historical record is mislabeled as v37 PASS',J['v22_round_only']==6 and J['v37_candidate_crosswalk_match']==41 and J['unmapped_manual_triage']==325)
RGL=json.loads((R/'V37_REGULON_SCORE_JOIN_AUDIT.json').read_text())
ck('Score-to-TRN join is reproducible',RGL['n_positive_background']==424 and RGL['n_top_quartile_including_ties']==110 and RGL['n_tested_regulons']==31 and RGL['n_BH_q_lt_0_10']==11 and RGL['archived_reference_comparison']['all_counts_exact'])
tex=(R/'journal_manuscript_v37_audit_implemented.tex').read_text()
ck('Manuscript gives concise data/code location','Data and Code Availability' in tex and 'versioned public repository snapshot' in tex and '372-check numerical suite' not in tex)
for n,ok,d in checks:print(('PASS' if ok else 'FAIL')+': '+n+((' — '+d) if d else ''))
print(f'{sum(ok for _,ok,_ in checks)}/{len(checks)} freeze checks passed')
if not all(ok for _,ok,_ in checks):raise SystemExit(1)
