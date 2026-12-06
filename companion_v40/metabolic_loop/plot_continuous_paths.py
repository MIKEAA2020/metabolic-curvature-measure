"""C1 interpolation of recorded solver-selected iML1515 flux states."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
z=np.load('continuous_loop_selected_states.npz')
fig,axes=plt.subplots(1,2,figsize=(8.5,3.15),layout='constrained')
for ax,(pair,title) in zip(axes,[(('b0722','b2283'),'sdhD / nuoG'),(('b1852','b2029'),'zwf / gnd')]):
 for rev,col,lab in [(0,'#087f8c','forward'),(1,'#be6749','reverse')]:
  states=z['_'.join(pair)+f'_eps0.125_rev{rev}'];mus=states[:,2717];ts=[];ys=[]
  for j in range(4):
   u=np.linspace(0,1,80);smooth=3*u*u-2*u*u*u;ts.extend(j+u);ys.extend((1-smooth)*mus[j]+smooth*mus[j+1])
  ax.plot(ts,ys,color=col,label=lab);ax.plot(np.arange(5),mus,'o',color=col,markersize=3)
 ax.set_title(title);ax.set_xlabel('normalized stage time');ax.set_ylabel('model biomass flux');ax.set_xticks(range(5));ax.grid(alpha=.15);ax.legend(frameon=False,fontsize=8)
fig.savefig('../metabolic_continuous_path_v26.png',dpi=210)
