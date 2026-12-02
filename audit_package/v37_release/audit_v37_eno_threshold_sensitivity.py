#!/usr/bin/env python3
"""Recompute Eno M1 event labels from saved fluxes across support thresholds.

This does not rerun LPs. It rebuilds active-set masks from the pinned flux
trajectory, sweep-specific bounds and the original detector tolerances.
"""
from pathlib import Path
import csv, hashlib, json
import numpy as np
from cobra.io import load_json_model

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'m1_detector_inputs'
NPZ=DATA/'download__m1_m3__m1_kd_eno.npz'
CSV=DATA/'download__m1_m3__m1_points_kd_eno.csv'
MODEL=DATA/'data__bigg_models__iML1515.json'
SCRIPT=DATA/'scripts__m1_active_set_curvature.py'
SUMMARY=DATA/'download__m1_m3__m1_summary.json'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
z=np.load(NPZ,allow_pickle=True)
V=z['V'];t=z['t'];base_lb=z['lb'];base_ub=z['ub'];rxn_ids=z['rxn_ids'].tolist()
model=load_json_model(str(MODEL));gene=next(g for g in model.genes if g.name=='eno')
idx=np.array([rxn_ids.index(r.id) for r in gene.reactions],dtype=int)
assert len(idx)==1 and rxn_ids[idx[0]]=='ENO'
# Rebuild parameter-dependent bounds exactly as m1_active_set_curvature.py.
lb=np.broadcast_to(base_lb,(len(t),len(base_lb))).copy()
ub=np.broadcast_to(base_ub,(len(t),len(base_ub))).copy()
lb[:,idx]=t[:,None]*base_lb[idx]
ub[:,idx]=t[:,None]*base_ub[idx]
valid=np.all(np.isfinite(V),axis=1)
D2=np.abs(V[2:]-2*V[1:-1]+V[:-2]).sum(axis=1)
trip=valid[:-2]&valid[1:-1]&valid[2:]
D2=np.where(trip,D2,np.nan);total=float(np.nansum(D2))
BND_TOL=1e-7
thresholds=[1e-4,1e-5,1e-6,1e-7,1e-8]
rows=[]; eventsets={}
for thr in thresholds:
    S=np.abs(V)>=thr
    at_bound=(np.abs(V-lb)<=BND_TOL)|(np.abs(V-ub)<=BND_TOL)
    B=S&at_bound
    evS=(S[:-2]!=S[2:]).any(axis=1)&trip
    evB=(B[:-2]!=B[2:]).any(axis=1)&trip
    ev=evS|evB
    idxs=np.where(ev)[0]
    eventsets[thr]=set(idxs.tolist())
    event_mass=float(np.nansum(D2[ev]))
    off=D2[~ev]
    off_pos=np.where((~ev)&(D2>1e-3))[0]
    rows.append({
      'material_threshold':thr,'binding_tolerance':BND_TOL,
      'n_event_centers':int(ev.sum()),'n_material_support_events':int(evS.sum()),
      'n_binding_events':int(evB.sum()),'event_mass_fraction':event_mass/total,
      'off_event_D2_total':float(np.nansum(off)),
      'max_off_event_D2':float(np.nanmax(off)),
      'off_event_centers_D2_gt_1e-3':[int(j+1) for j in off_pos],
      'all_event_centers':[int(j+1) for j in idxs],
    })
# Verify the two archived support masks and stored CSV event labels.
checks={
 'stored_S_1e-6_exact':bool(np.array_equal(np.abs(V)>=1e-6,z['S'])),
 'stored_B_1e-6_exact':bool(np.array_equal((np.abs(V)>=1e-6)&(((np.abs(V-lb)<=BND_TOL)|(np.abs(V-ub)<=BND_TOL))),z['B'])),
 'stored_S_1e-5_exact':bool(np.array_equal(np.abs(V)>=1e-5,z['S5'])),
 'stored_B_1e-5_exact':bool(np.array_equal((np.abs(V)>=1e-5)&(((np.abs(V-lb)<=BND_TOL)|(np.abs(V-ub)<=BND_TOL))),z['B5'])),
}
with CSV.open(newline='') as f: table=list(csv.DictReader(f))
csv_event={int(i):int(float(r['event'])) for i,r in enumerate(table)}
main_set=eventsets[1e-6]
checks['csv_main_event_labels_match']=bool(all(csv_event.get(j+1,0)==int(j in main_set) for j in range(len(D2))))
checks['n_points_121_all_valid']=bool(len(t)==121 and valid.all())
assert all(checks.values()),checks
# Report the large D2 centers whose status changes at 1e-5 vs the main 1e-6.
large=[j for j,x in enumerate(D2) if np.isfinite(x) and x>1e-3]
changed=[{'center_row':int(j+1),'t':float(t[j+1]),'D2':float(D2[j]),
          'event_at_1e-6':bool(j in eventsets[1e-6]),
          'event_at_1e-5':bool(j in eventsets[1e-5])}
         for j in large if (j in eventsets[1e-6])!=(j in eventsets[1e-5])]
report={
 'source_commit':'c796b8907a00f36f4e951e5ce749a48ad583b92a',
 'purpose':'threshold-sensitivity of operational M1 event labels for the eno titration; no LPs rerun',
 'n_points':int(len(t)),'n_valid':int(valid.sum()),'n_reactions':int(V.shape[1]),
 'D2_total':total,'binding_tolerance':BND_TOL,
 'threshold_rows':rows,'large_D2_status_changes_1e-6_to_1e-5':changed,
 'checks':checks,
 'input_sha256':{p.name:sha(p) for p in [NPZ,CSV,MODEL,SCRIPT,SUMMARY]},
 'interpretation':'At the archived 1e-6 material threshold, the Eno sweep has 20 event centers and event-mass fraction 0.93448765; at the pre-existing 1e-5 robustness threshold, the count remains 20 but marker locations change and event-mass fraction rises to 0.99999586. The two dominant off-event centers at the primary threshold are recaptured at 1e-5. Labels are threshold-sensitive and non-nested; this supports an operational-threshold explanation for the off-event block, not a claim of a biological event or of threshold-invariant detection.'
}
out=ROOT/'V37_ENO_THRESHOLD_SENSITIVITY.json';out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
