"""Exact structural check and floating-point candidate inspection; no optimality certificate."""
import json
import sys
sys.path.insert(0,"evidence")
from lp_engine_m4 import _parse_dnf, disabled_reactions
from fractions import Fraction
from pathlib import Path
import numpy as np
p=Path('evidence/m4_step3');m=json.loads((p/'iML1515.json').read_text());rs=m['reactions'];idx={r['id']:i for i,r in enumerate(rs)};i=idx['MN2tpp'];j=idx['MN2tipp'];a=rs[i];b=rs[j];keys=set(a['metabolites'])|set(b['metabolites'])
for k in keys:assert Fraction(str(a['metabolites'].get(k,0)))+Fraction(str(b['metabolites'].get(k,0)))==0
print('Exact rational stoichiometric cancellation:',{k:(a['metabolites'].get(k,0),b['metabolites'].get(k,0)) for k in sorted(keys)})
assert (a['lower_bound'],a['upper_bound'],b['lower_bound'],b['upper_bound'])==(0,1000,0,1000)
dnf={r['id']:(_parse_dnf(r['gene_reaction_rule']) if r['gene_reaction_rule'].strip() else []) for r in rs}
disabled=set(disabled_reactions(dnf,['b0722'])) | set(disabled_reactions(dnf,['b2283']))
assert a['id'] not in disabled and b['id'] not in disabled
print('Both original bounds',a['lower_bound'],a['upper_bound'],'neither disabled in probed pair.')
z=np.load(p/'face_probe_numerical.npz');R=len(rs);v=z['base'][:R];anchor=z['anchor'];pvar=z['base'][R:2*R];mvar=z['base'][2*R:];
width=min(anchor[i]-v[i],1000-v[i],1000-v[j],5000-(v[j]-anchor[j]));print('numerical base MN2tpp, MN2tipp',v[i],v[j]);print('numerical anchor MN2tpp, MN2tipp',anchor[i],anchor[j]);print('numerical permitted width',width)
assert anchor[i]>v[i] and v[j]>=anchor[j]-1e-12 and width>1e-5
# The exact same algebra applies to the lifted LP direction: dv_i=dv_j=1; dm_i=-1; dp_j=1.
# All coefficients are rational and therefore this homogeneous linear identity is exact.
assert all(Fraction(str(a['metabolites'].get(k,0)))+Fraction(str(b['metabolites'].get(k,0)))==0 for k in keys)
assert Fraction(-1)+Fraction(1)==0
for alpha in [0.,.25,.5,1.]:
 t=alpha*width;flux=v.copy();flux[i]+=t;flux[j]+=t
 val=np.abs(flux-anchor).sum();print('alpha',alpha,'t',t,'L1 objective',val,'drift',val-np.abs(v-anchor).sum())
print('Candidate gives an algebraic flat direction if treated as exact feasible/optimal; numerical feasibility and optimality are not exact certificates.')
