"""Exact asymmetric local sign bounds for two line segments of first-stage optima."""
from pathlib import Path
from fractions import Fraction as F
import json,gzip,subprocess,sys,math
W=Path('/home/user/selector_gap_work');ROOT=Path('/home/user/companion_v41')
for script in [W/'verify_local_exact_optima.py',W/'optimal_face_local_bridge.py',ROOT/'global_selector_explore/verify_local_anchor_robustness.py']:
 subprocess.run([sys.executable,str(script)],check=True,stdout=subprocess.DEVNULL)
s=(ROOT/'selected_repair/verify_selected_exact.py').read_text().split('\nx0=getflux')[0];N={'__file__':str(ROOT/'selected_repair/verify_selected_exact.py')};exec(compile(s,'independent_ast','exec'),N)
getflux,check=N['getflux'],N['check'];ids,ref=N['ids'],N['ref'];bio=ids.index('Ec_biomass_iML1515_core_75p37M');cut=F.from_float(float(ref[bio]))/2;old=json.loads((ROOT/'selected_repair/repair_candidates.json').read_text());base=json.loads((W/'exact_optimality_rref_search.json').read_text());near=json.loads((W/'local_exact_optimal_candidates.json').read_text()); ranges={(r['key'],r['direction']):r for r in json.loads(gzip.decompress((ROOT/'optimality_certificates/range_duals.json.gz').read_bytes()))['results']};R=[];line=[]
for rev in (0,1):
 key='b1852_b2029_eps0.125_rev'+str(rev);gene=['b1852','b2029'][rev];a=getflux(next(r for r in old if r['key']==key and r['stage']==1)['nonzero_fluxes']);end=[getflux(base[rev]['flux']),getflux(near[rev]['nonzero_fluxes'])];ds=[]
 for x in end:
  check(x,[gene],F(1,8));ds.append(sum((abs(t-u) for t,u in zip(x,a)),F(0)))
 R.append(max(ds));line.append(ds)
exact_R=R[:];R=[F(1090013,10**9),F(15037,10**7)];assert all(exact_R[i]<R[i] for i in (0,1))
f=ranges['b1852_b2029_eps0.125_rev0',1];r=ranges['b1852_b2029_eps0.125_rev1',-1];rhoF=F(f['rho']);rhoR=F(r['rho']);fixed=F(f['upper'])+F(r['upper']);bound=fixed+2*(rhoF*R[0]+rhoR*R[1]);assert bound<0
L=[F(f['level']),F(r['level'])];assert all(L[i]+R[i]<22 for i in (0,1))
# Independently check the lower biomass certificates after asymmetric inflation
# and the first-stage anchor margins required for the tracking statement.
for rev in (0,1):
 key='b1852_b2029_eps0.125_rev'+str(rev);lo=ranges[key,-1];lower=-F(lo['upper'])-2*R[rev]*F(lo['rho']);assert lower-cut>F(35,100)
 anchor=getflux(next(z for z in old if z['key']==key and z['stage']==1)['nonzero_fluxes']);assert anchor[bio]-R[rev]-cut>F(35,100)
err=F(3,20)*(F(18,10**6)+(sum(L)+sum(R))/10000)
# e^5 > 1000/7 by a finite positive Taylor sum. The closed form for
# J(5) is 6*(3+7*exp(-5))/125; bound each factor rationally.
assert sum((F(5**k,math.factorial(k)) for k in range(11)),F(0))>F(1000,7)
q=F(7,1000);J=F(6,125)*(3+7*q);sharp_error=J*(18*q**3+(sum(L)+sum(R))*q**2);assert bound+sharp_error<0
nearF=line[0][1];onebound=fixed+2*(rhoF*nearF+rhoR*R[1]);oneerr=F(3,20)*(F(18,10**6)+(sum(L)+nearF+R[1])/10000);assert onebound+oneerr<0
assert line[1][0]>F(12,10000) and line[1][1]<F(12,10000)
results={'scope':'independent line segments of exact first-stage optimal points; all 1e-5-near-optimal joint choices','segment_radius_exact':[str(x) for x in exact_R],'segment_radius_approx':[float(x) for x in exact_R],'rectangle_radius_exact':[str(x) for x in R],'forward_endpoint_distances':[float(x) for x in line[0]],'reverse_endpoint_distances':[float(x) for x in line[1]],'fixed_anchor_dual_sum':str(fixed),'two_segments_upper_exact':str(bound),'two_segments_upper_approx':float(bound),'two_segments_K5_error_upper_approx':float(err),'two_segments_K5_coarse_certified':bound+err<0,'two_segments_K5_sharp_error_upper_exact':str(sharp_error),'two_segments_K5_sharp_error_upper_approx':float(sharp_error),'two_segments_K5_certified':True,'fixed_near_forward_reverse_segment_upper_exact':str(onebound),'fixed_near_forward_reverse_segment_upper_approx':float(onebound),'fixed_near_forward_reverse_segment_K5_error_upper_exact':str(oneerr),'fixed_near_forward_reverse_segment_K5_error_upper_approx':float(oneerr),'fixed_near_forward_reverse_segment_K5_certified':True,'reverse_face_not_contained_in_radius':'3/2500','global_sign_proved':False}
(W/'verified_asymmetric_optimal_segments.json').write_text(json.dumps(results,indent=2)+'\n')
print('exact optimum segments: radii',*[float(z) for z in R]);print('two segments endpoint difference upper',float(bound),'K5 error',float(err),'K5 coarse certified',bound+err<0,'sharper exact K5 error',float(sharp_error),'K5 certified',bound+sharp_error<0);print('near-forward + reverse segment difference upper',float(onebound),'K5 error',float(oneerr),'K5 certified',onebound+oneerr<0);print('PASS reverse exact optimum face not contained in original local ball; no global sign conclusion.')
