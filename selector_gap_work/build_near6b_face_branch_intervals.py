"""Generate exact interval traces and a possible contradiction for face branch tree."""
from pathlib import Path
from fractions import Fraction as F
import importlib.util,json
W=Path('/home/user/selector_gap_work');P=Path('/home/user/companion_v41/global_selector_explore');spec=importlib.util.spec_from_file_location('prop',P/'stoichiometric_propagation/exact_stoichiometric_propagation.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
base=json.loads((W/'near6_face_propagated_intervals.json').read_text())['results'];logs=json.loads((W/'near6b_face_branch_results.json').read_text())['logs'];states=[{():True},{():True}];pruned=[]
for step in sorted({x['step'] for x in logs}):
 pair=[x for x in logs if x['step']==step];good=[x for x in pair if x['result']['status']=='optimal'];assert len(good)>=1;rev=pair[0]['direction'];parent=tuple(tuple(t) for t in good[0]['result']['path'][:-1]);assert parent in states[rev];del states[rev][parent]
 for z in pair:
  path=parent+((z['branch_index'],z['side'],z['point']),)
  if z['result']['status']=='optimal':assert path==tuple(tuple(t) for t in z['result']['path']);states[rev][path]=True
  else:assert z['result']['status']=='interval-infeasible';pruned.append((rev,path))
def floor(q):return q.numerator//q.denominator
def ceil(q):return -((-q.numerator)//q.denominator)
out=[]
for number,(rev,path) in enumerate([(i,p) for i in (0,1) for p in states[i]]+pruned):
 b=base[rev];G=b['grid'];L=b['lower_ticks'].copy();H=b['upper_ticks'].copy()
 for j,side,point in path:
  q=F.from_float(float(point))*G
  if side=='L':H[j]=min(H[j],ceil(q))
  else:L[j]=max(L[j],floor(q))
 initL=L.copy();initH=H.copy();trace=[];contradiction=None
 if any(l>u for l,u in zip(L,H)):contradiction={'kind':'initial','j':next(j for j,(l,u) in enumerate(zip(L,H)) if l>u)}
 for step in range(25):
  if contradiction:break
  changes=0
  for ri,row in enumerate(mod.rows):
   if not row:continue
   lo=[min(c*L[j],c*H[j]) for j,c in row];hi=[max(c*L[j],c*H[j]) for j,c in row];slo=sum(lo,F(0));shi=sum(hi,F(0))
   for k,(j,c) in enumerate(row):
    x=-(shi-hi[k])/c;y=-(slo-lo[k])/c;low=floor(min(x,y));up=ceil(max(x,y));newL=max(L[j],low);newH=min(H[j],up)
    if newL>newH:contradiction={'kind':'row','row':ri,'j':j,'new_lower':newL,'new_upper':newH};break
    if newL!=L[j] or newH!=H[j]:L[j]=newL;H[j]=newH;trace.append([ri,j,newL,newH]);changes+=1
   if contradiction:break
  if not changes or contradiction:break
 record={'number':number,'order':rev,'path':path,'grid':G,'initial_lower_ticks':initL,'initial_upper_ticks':initH,'lower_ticks':L,'upper_ticks':H,'trace':trace,'contradiction':contradiction,'expected_pruned':(rev,path) in pruned};out.append(record);print('leaf',number,'rev',rev,'path',len(path),'deductions',len(trace),'pruned',record['expected_pruned'],'contradiction',contradiction,flush=True)
(W/'near6b_face_branch_intervals.json').write_text(json.dumps({'status':'candidate traces only','leaves':out},indent=2)+'\n')
