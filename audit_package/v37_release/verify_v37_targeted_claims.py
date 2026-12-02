#!/usr/bin/env python3
"""Targeted, commit-pinned checks for v37 additions; not the 372 suite."""
from __future__ import annotations
import csv, hashlib, json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parent
COMMIT='c796b8907a00f36f4e951e5ce749a48ad583b92a'
checks=[]
def check(name,condition,detail=''):
    checks.append((name,bool(condition),detail))

def load(p): return json.loads((ROOT/p).read_text())

m1=load('multiplicity_inputs/m1_m3/m1_summary.json')['sweeps']
check('M1 summary has 13 runs',len(m1)==13,str(len(m1)))
controls={'ijo_glucose','kd_aceA'}
cross={k:v for k,v in m1.items() if k not in controls}
check('M1 crossing family has 11 runs',len(cross)==11,str(len(cross)))
frac=[v['D2_mass_on_events'] for v in cross.values()]
check('M1 crossing event-mass range',math.isclose(min(frac),0.9344876536204704,rel_tol=1e-12) and math.isclose(max(frac),1.0,abs_tol=5e-12),f'{min(frac):.12g}–{max(frac):.12g}')
check('M1 iJO glucose control summary',m1['ijo_glucose']['n_events']==2 and abs(m1['ijo_glucose']['D2_mass_on_events']-0.009954170040595)<1e-14,str(m1['ijo_glucose']))
check('M1 aceA no-event control summary',m1['kd_aceA']['n_events']==0 and m1['kd_aceA'].get('D2_mass_on_events') is None and abs(m1['kd_aceA']['D2_total']-5.191305176806777e-11)<1e-21,str({k:m1['kd_aceA'].get(k) for k in ('n_events','D2_total','D2_mass_on_events')}))

with (ROOT/'multiplicity_inputs/novelty_v15_reaction_sampling_e22.csv').open(newline='') as f:E=list(csv.DictReader(f))
with (ROOT/'multiplicity_inputs/deepseek_bridge/v6_layer_decision.csv').open(newline='') as f:V=list(csv.DictReader(f))
e={r['gene_bnumber'] for r in E};v={r['gene_bnumber'] for r in V}
zero={r['gene_bnumber'] for r in V if float(r['kappa_mu'])==0}
expected_zero={'b0007','b0008','b1676','b1854','b2464','b2889','b3572','b4069','b4094'}
check('E22 panel has 435 genes',len(E)==435,str(len(E)))
check('All E22 sample variances positive',all(float(r['kappa_V_variance'])>0 for r in E),str(sum(float(r['kappa_V_variance'])>0 for r in E)))
check('V6 score join has 433 genes',len(V)==433,str(len(V)))
check('435→433 exact unmatched IDs',e-v=={'b4468','s0001'},','.join(sorted(e-v)))
check('433→424 exact zero-score IDs',zero==expected_zero and len(V)-len(zero)==424,','.join(sorted(zero)))

v1=load('multiplicity_inputs/deepseek_bridge/v1_value_function.json')
atom=abs(v1['atoms'][0]['delta_phi_slope']);v1ratio=atom/3807.6
check('V1 single atom, 12-event cut',v1['phi_atoms_real']==1 and v1['v_events_total']==12 and math.isclose(v1['atoms'][0]['t_event'],0.03582855224609372),f'{atom:.10g}, t={v1["atoms"][0]["t_event"]:.9g}')
check('V1 ratio reproduced from atom and report-script denominator',math.isclose(v1ratio,1.69e-6,rel_tol=0.02),f'{atom:.10g}/3807.6={v1ratio:.8g}')
v6=load('multiplicity_inputs/deepseek_bridge/v6_layer_decision.json')['value_kink_census']
check('V6 path ratio from stored totals',v6['n_grid_points']==57 and v6['n_value_kinks_total']==4 and math.isclose(v6['value_strain_total']/v6['flux_strain_total'],v6['value_over_flux_mass_ratio'],rel_tol=1e-12),f'{v6["value_over_flux_mass_ratio"]:.12g}')

with (ROOT/'V37_MULTIPLICITY_AUDIT.csv').open(newline='') as f:mult=list(csv.DictReader(f))
m1q=[float(r['BH_q']) for r in mult if r['family'].startswith('M1 event-vs-nonevent')]
check('M1 BH family covers all 11 tests and all q<0.05',len(m1q)==11 and max(m1q)<0.05,f'n={len(m1q)}, max q={max(m1q):.8g}')
check('Multiplicity audit pinned to inspected source commit',all(r['repo_commit']==COMMIT for r in mult if r['repo_commit']!='local v37 working source'),COMMIT)
text=(ROOT/'journal_manuscript_v37_audit_implemented.tex').read_text()
for phrase in ['Supplementary Table S1.','Supplementary Table S2.','Supplementary Table S3.','four tested branch-degree cutoffs','rather than pooled into a single paper-wide family']:
 check(f'Manuscript contains {phrase}',phrase in text)

failed=[x for x in checks if not x[1]]
for name,ok,detail in checks:print(('PASS' if ok else 'FAIL')+': '+name+((' — '+detail) if detail else ''))
print(f'{len(checks)-len(failed)}/{len(checks)} targeted checks passed; this is not a 372-check v37 suite.')
if failed:raise SystemExit(1)
