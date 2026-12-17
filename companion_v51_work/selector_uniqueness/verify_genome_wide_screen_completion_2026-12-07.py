#!/usr/bin/env python3
"""Audit the archived genome screen and distinguish it from the refresh."""
from __future__ import annotations
import hashlib, json
from collections import Counter
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
FINAL=HERE/'genome_wide_screen_v51.json'
STREAM=HERE/'genome_wide_screen_v51.jsonl'
MODEL=ROOT/'data/bigg_models/iML1515.json'
REFRESH=HERE/'refresh_20261207'
OUT=HERE/'GENOME_WIDE_SCREEN_COMPLETION_AUDIT_2026-12-07.json'

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()

def main():
    final=json.loads(FINAL.read_text())
    rows=final['rows']
    model=json.loads(MODEL.read_text())
    genes=[str(g['id']) for g in model['genes']]
    expected={()}|{(g,) for g in genes}
    keys=[tuple(r.get('ko',[])) for r in rows]
    missing=sorted(expected-set(keys)); extra=sorted(set(keys)-expected)
    duplicate=len(keys)-len(set(keys))
    statuses=Counter(str(r.get('status')) for r in rows)
    unique=Counter(repr(r.get('numerically_unique_stage3')) for r in rows)
    with STREAM.open() as f:
        stream=[]; errors=[]
        for n,line in enumerate(f,1):
            try: stream.append(json.loads(line))
            except Exception as e: errors.append({'line':n,'error':str(e)})
    sb={tuple(r.get('ko',[])):r for r in stream}
    diffs=[]
    for r in rows:
        k=tuple(r.get('ko',[])); old=sb.get(k)
        if old is not None:
            fields=sorted(x for x in set(r)|set(old) if r.get(x)!=old.get(x))
            if fields: diffs.append({'ko':list(k),'differing_fields':fields})
    counts=final.get('counts',{})
    all_pass=(len(rows)==1517 and len(genes)==1516 and not duplicate and not missing and not extra
        and all(r.get('status')=='ok' and r.get('numerically_unique_stage3') is True
                and r.get('direction_test',{}).get('status')=='optimal'
                and r.get('direction_test',{}).get('nonzero_direction') is False for r in rows)
        and counts=={'ok':1517,'unique':1517,'nonunique':0,'inconclusive':0,'lex_infeasible':0,'errors':0})
    refresh_files=sorted(p.name for p in REFRESH.glob('*') if p.is_file()) if REFRESH.exists() else []
    out={
      'review_date':'2026-12-07',
      'status':'ARCHIVED_GENOME_WIDE_SCREEN_COMPLETE_SEPARATE_REFRESH_NOT_PRESENT' if all_pass and not refresh_files else 'REQUIRES_REVIEW',
      'archived_screen':{
        'expected_tasks_from_model':len(expected),'genes_in_model':len(genes),'rows':len(rows),
        'counts':counts,'elapsed_seconds':final.get('elapsed_s'),'row_status_counts':dict(statuses),
        'numerically_unique_stage3_counts':dict(unique),'duplicates':duplicate,
        'missing_tasks':[list(k) for k in missing],'extra_tasks':[list(k) for k in extra],
        'all_final_rows_passed_numerical_two_probe_screen':all_pass,
        'jsonl_rows':len(stream),'jsonl_parse_errors':errors,
        'jsonl_task_keys_match_final_json':set(sb)==set(keys),
        'jsonl_final_row_differences':diffs,
        'interpretation':'The consolidated JSON is authoritative; its b0116 row includes successful retries absent from the append-only stream.'},
      'separate_refresh_20261207':{
        'directory_exists':REFRESH.is_dir(),'files':refresh_files,
        'last_recorded_checkpoint_rows':988,'expected_tasks':1517,
        'completion_established':False,
        'interpretation':'The distinct refresh directory/output is absent in this checkout; historical completion does not imply refresh completion.'},
      'sha256':{str(p.relative_to(ROOT)):sha(p) for p in (FINAL,STREAM,MODEL)},
      'limits':['Recorded numerical/tolerance screen only; this script does not rerun the LPs.','No exact uniqueness certificate is claimed.']}
    OUT.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'tasks':len(rows),'all_final_rows_passed':all_pass,
        'jsonl_differences':diffs,'refresh_directory_exists':REFRESH.is_dir(),'output':str(OUT.relative_to(ROOT))},indent=2))
if __name__=='__main__': main()
