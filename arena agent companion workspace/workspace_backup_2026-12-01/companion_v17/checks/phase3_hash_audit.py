"""Run pinned Phase III functions for three Phase-I failures across hash seeds."""
import os,sys,json,subprocess
from pathlib import Path
P=Path(__file__).resolve().parents[1]; source=P/'evidence/v16_adjudication/artifacts'
if len(sys.argv)>1:
 out=[]
 for n,component in [('H','ALA'),('I','FBP'),('J','AcCoA')]:
  src=(source/f'autopoiesis_network_{n}.py').read_text();ns={'__name__':'hash_audit'};exec(compile(src[:src.find('print("=" * 78)')],str(source/f'autopoiesis_network_{n}.py'),'exec'),ns)
  net=ns['network_'+n];related=set()
  for reaction in net['reactions']:
   if component in reaction['stoich']:
    related.update(x for x in reaction['stoich'] if x!=component and x not in net['food'])
  chosen=list(related)[:5];orig=ns['simulate_network_recover'];initial=[]
  def capture(*args,**kwargs):
   d=kwargs.get('init');trajectory=orig(*args,**kwargs);vals=[z[component] for z in trajectory];initial.append({'input':{x:d[x] for x in [component]+chosen},'effective':{x:trajectory[0][x] for x in [component]+chosen},'stats':{'mean':sum(vals)/len(vals),'min':min(vals),'max':max(vals),'count':len(vals)},'target_trajectory':vals});return trajectory
  ns['simulate_network_recover']=capture
  result=ns['phase_iii_verdict'](net,component,T=500)
  out.append({'network':n,'component':component,'related_count':len(related),'selected_order':chosen,'recovery_inits':initial,'result':result})
 print(json.dumps(out));sys.exit()
allruns=[]
for seed in range(12):
 env={**os.environ,'PYTHONHASHSEED':str(seed),'OPENBLAS_NUM_THREADS':'1'}
 result=subprocess.run([sys.executable,__file__,'worker'],capture_output=True,text=True,env=env,check=True)
 rows=json.loads(result.stdout);allruns.append({'hashseed':seed,'rows':rows})
 for row in rows:
  r=row['result'];print(seed,row['network'],row['component'],'related',row['related_count'],'selected',','.join(row['selected_order']),'fraction',round(r['recovery_traj_above_frac'],6),'summary_gate',r['contractible_pass'],'final',r['phase_iii_pass'],flush=True)
(P/'evidence/phase3_pass11/hash_seed_runs.json').write_text(json.dumps(allruns,indent=2))
