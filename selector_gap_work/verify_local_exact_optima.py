"""Independent exact verification of first-stage optima in the v37 local balls."""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess,sys
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41')
subprocess.run([sys.executable,str(W/'verify_exact_first_stage_optima.py')],check=True)
s=(ROOT/'selected_repair/verify_selected_exact.py').read_text().split('\nx0=getflux')[0];n={'__file__':str(ROOT/'selected_repair/verify_selected_exact.py')};exec(compile(s,'independent_checker','exec'),n)
getflux,check,wt=n['getflux'],n['check'],n['wt'];a=getflux(wt['nonzero_fluxes']);old=json.loads((ROOT/'selected_repair/repair_candidates.json').read_text());data=json.loads((W/'local_exact_optimal_candidates.json').read_text());optimal=json.loads((W/'verified_exact_first_stage_optima.json').read_text());res=[]
for rev,z in enumerate(data):
 key='b1852_b2029_eps0.125_rev'+str(rev);assert z['key']==key and z['status']=='candidate';gene=['b1852','b2029'][rev];x=getflux(z['nonzero_fluxes']);check(x,[gene],F(1,8));val=sum((abs(t-u) for t,u in zip(x,a)),F(0));assert val==F(optimal[rev]['exact_optimum']);b=getflux(next(r for r in old if r['key']==key and r['stage']==1)['nonzero_fluxes']);check(b,[gene],F(1,8));d=sum((abs(t-u) for t,u in zip(x,b)),F(0));assert d<F(12,10000);res.append({'key':key,'objective_exact':str(val),'distance_exact':str(d),'distance_approx':float(d),'local_radius':'3/2500','exact_optimal':True});print('PASS',key,'exact optimal and L1 distance to repaired anchor',float(d),'<0.0012',flush=True)
(W/'verified_local_exact_optima.json').write_text(json.dumps(res,indent=2)+'\n');print('PASS a pair of exact first-stage optimizers satisfies both v37 anchor-radius assumptions; subsequent sign and tracking claims require the independently certified v37 hypotheses.')
