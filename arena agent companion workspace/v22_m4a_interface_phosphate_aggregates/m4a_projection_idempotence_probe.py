"""Run selected pinned M4a LP reconstructions twice; no historic data modified."""
import os,runpy
os.chdir('/home/user/companion_v17')
p='checks/m4a_optimal_face_probe.py'
s=open(p).read();pre=s.split("pair=('b0722','b2283'); eps=.125")[0]
ctx={'__name__':'__main__'};exec(compile(pre,p,'exec'),ctx)
np=ctx['np'];run=ctx['run'];vwt=ctx['vwt'];S=ctx['S']; eps=.125
for g in ['b0722','b2283']:
 a,limits,beq,idx=run((g,),eps,vwt);v=a.x[:len(vwt)];b,_,_,_=run((g,),eps,v)
 print('gene',g,'first objective',a.fun,'first L1 movement',float(np.abs(v-vwt).sum()),'second objective',b.fun,'second movement',float(np.abs(b.x[:len(vwt)]-v).sum()),'first S residual',float(np.max(np.abs(S@v))),'second S residual',float(np.max(np.abs(S@b.x[:len(vwt)]))))
print('Floating point values illustrate projection identity; abstract result is exact if LPs solved exactly.')
