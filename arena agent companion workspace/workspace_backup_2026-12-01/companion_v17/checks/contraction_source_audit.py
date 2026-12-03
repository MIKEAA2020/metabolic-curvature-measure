from pathlib import Path
import csv, math, collections, numpy as np
P=Path('evidence/contraction_pass13')
def load(name,marker):
 s=(P/name).read_text();assert marker in s;ns={'__name__':'audit'};exec(compile(s[:s.index(marker)],name,'exec'),ns);return ns
base=load('t_iteration_simulation.py','# Run\n# ')
# Reproduce grid control examples using source functions.
K=np.array([[x,y] for x in np.linspace(.05,.95,5) for y in np.linspace(.05,.95,5)])
for lam in [.5,.7]:
 ds,_=base['simulate'](K,base['build_T'](True),n_iter=40,lam=lam);fit=base['fit_geometric'](ds,skip=5);print('base grid expansion control lambda',lam,'q',fit['q'],'r2',fit['r2']);assert abs(fit['q']-{.5:.518237,.7:.707457}[lam])<2e-6
ext=load('t_iteration_robustness_extension.py','np.random.seed(42)')
rows=list(csv.DictReader((P/'t_iteration_robustness_extension_results.csv').open()));print('archived verdicts',dict(collections.Counter(r['verdict'].split(' (')[0] for r in rows)),'q rounded to one',sum(float(r['fitted_q'])==1 for r in rows))
for d,pname,start,lam in [(2,'canonical','halton 27',.7),(10,'k=7 rotated','random 27',.9),(2,'k=7 rotated','halton 27',0.)]:
 profile=next(p for p in ext['PROFILES'] if p[0]==pname);K={'halton 27':ext['start_halton_d'],'random 27':ext['start_random_d'],'corners 8':ext['start_corners_d']}[start](d);ds=ext['simulate'](K,ext['build_T'](d,profile),n_iter=40,lam=lam);fit=ext['fit_geometric'](ds);row=next(r for r in rows if int(r['dimension'])==d and r['profile']==pname and r['starting_set']==start and float(r['lambda'])==lam)
 print('extension',d,pname,start,lam,'q',fit['q'],'archived',row['fitted_q'],'r2',fit['r2'],'zero_tail',sum(ds[5:]==0));assert abs(fit['q']-float(row['fitted_q']))<2e-5
# Distinct source sampling box and product are recoverable from seeded program.
lip=load('lipschitz_constants_per_optic.py','# Run for several dimensions')
liprows=list(csv.DictReader((P/'lipschitz_constants_per_optic.csv').open()));errors=[]
for d in [2,3,5,10,20]:
 for i in range(1,8):
  f,_=lip['make_forward_map'](i,d);v=lip['numerical_lip_estimate'](f,d,n_samples=2000);r=next(x for x in liprows if int(x['d'])==d and int(x['optic'])==i);errors.append(abs(v-float(r['numerical_estimate'])))
print('per-optic 35 max error',max(errors),'worst-per-optic product',np.prod([max(float(r['numerical_estimate']) for r in liprows if int(r['optic'])==i) for i in range(1,8)]));assert max(errors)<1e-12
# In-place moving nearest-cloud projection can jump even for T=0.
for delta in [1e-1,1e-3,1e-6]:
 k1=np.array([[-1.],[1+delta]]);k2=np.array([[-1-delta],[1.]]);T=lambda x:np.zeros_like(x);a=base['apply_T_reg'](k1,T,.7);b=base['apply_T_reg'](k2,T,.7)
 print('moving nearest projection',delta,'input Hausdorff',base['hausdorff'](k1,k2),'output Hausdorff',base['hausdorff'](a,b))
 assert np.isclose(base['hausdorff'](a,b),1.4)
q=.7*math.sqrt(1.15**2+(.03*math.pi)**2+.55**2)*.55*(.65+.1*math.pi*math.sqrt(2))*.7*(.5+.05*math.pi)*.55
print('base control composite analytic bound',q);assert q<1
