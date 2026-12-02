#!/usr/bin/env python3
"""Create a first-pass row-level port inventory from the historical 372 ledger.

This is a triage artifact, not a v37 suite and does not mark a check passed.
"""
from pathlib import Path
import csv,json,hashlib,re,collections
ROOT=Path(__file__).resolve().parent
LEGACY=ROOT/'legacy_suite_inputs'/'v32_number_audit.json'
LEGACY_SCRIPT=ROOT/'legacy_suite_inputs'/'audit_v32_numbers.py'
CROSS=ROOT/'V37_NUMBER_CROSSWALK.csv'
OUT=ROOT/'V37_372_CHECK_PORT_INVENTORY.csv'
SUMMARY=ROOT/'V37_372_CHECK_PORT_INVENTORY.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def basenames(text):
    out=set()
    for token in re.findall(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+',text):out.add(token.rsplit('/',1)[-1])
    # Many historical rows name a JSON/CSV file followed by a field path,
    # without retaining its directory prefix.
    out.update(re.findall(r'[A-Za-z0-9_.-]+\.(?:json|csv|py|tex|pdf|npz|gz|txt|bib)',text,flags=re.I))
    return out
legacy=json.loads(LEGACY.read_text());
with CROSS.open(newline='') as f: cross=list(csv.DictReader(f))
bybase=collections.defaultdict(list)
for row in cross:
    for name in basenames(row.get('source_artifact_paths','')):bybase[name].append(row.get('manuscript_location',''))
rows=[]
for c in legacy['checks']:
    cid=c['id']; fam=cid.split('-')[0]; hay=' '.join(str(c.get(k,'')) for k in ('artifact','claim','note'))
    candidates=sorted(set(loc for base in basenames(c.get('artifact','')) for loc in bybase.get(base,[])))
    if cid.startswith('V22-'):
        disp='LEGACY-ROUND-ONLY; do not port as numerical v37 test'
        rationale='Assertion checks V22/V15 editorial round, old count prose, or reverse-diff against prior manuscript; v37 requires fresh claim-specific test or is inapplicable.'
    elif candidates:
        disp='CANDIDATE-MAP; manual version/claim verification required'
        rationale='Artifact basename overlaps an existing v37 crosswalk row; this is only a candidate link, not proof the v37 claim/value is identical.'
    else:
        disp='UNMAPPED; manual triage required'
        rationale='No artifact-basename match to current v37 number crosswalk; identify whether claim persists, changed, or is obsolete.'
    rows.append({'legacy_id':cid,'family':fam,'legacy_claim':c.get('claim',''),'legacy_artifact':c.get('artifact',''),'legacy_value':c.get('value',''),'legacy_status':c.get('status',''),'legacy_note':c.get('note',''),'candidate_v37_crosswalk_locations':' | '.join(candidates),'v37_disposition':disp,'triage_rationale':rationale,'v37_command':'','v37_result':'NOT RUN'})
if len(rows)!=372 or legacy.get('n_pass')!=372 or legacy.get('n_fail')!=0:raise SystemExit('legacy record does not match expected 372/372 baseline')
with OUT.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
fam=collections.Counter(r['family'] for r in rows);disp=collections.Counter(r['v37_disposition'] for r in rows)
report={'purpose':'initial triage only; not the v37 372-check suite','historical_source_commit':'7feed5a139bff7a5ed2faf7a18337e0ed1bb729c','historical_script':'legacy_suite_inputs/audit_v32_numbers.py','historical_report':'legacy_suite_inputs/v32_number_audit.json','historical_checks':len(rows),'historical_pass':legacy['n_pass'],'historical_fail':legacy['n_fail'],'v22_round_only':sum(r['legacy_id'].startswith('V22-') for r in rows),'v37_candidate_crosswalk_match':sum(r['v37_disposition'].startswith('CANDIDATE') for r in rows),'unmapped_manual_triage':sum(r['v37_disposition'].startswith('UNMAPPED') for r in rows),'family_counts':dict(sorted(fam.items())),'disposition_counts':dict(disp),'sha256':{'audit_v32_numbers.py':sha(LEGACY_SCRIPT),'v32_number_audit.json':sha(LEGACY),'V37_NUMBER_CROSSWALK.csv':sha(CROSS),'V37_372_CHECK_PORT_INVENTORY.csv':sha(OUT)},'warning':'The historical program is hard-coded to journal_manuscript_v22.tex and companion_categorical_v15.tex. Its 372/372 record is a historical result, not validation of v37. Candidate links are basename-based and need human verification.'}
SUMMARY.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
