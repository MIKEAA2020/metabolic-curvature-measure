"""Figure for the selected controlled exchange realization, not empirical data."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from check_kinetic_realization import run
hs=np.array([.04,.03,.02,.01,.005,.002]);co=[];marg=[]
for h in hs:
 p,_,m1=run(h);q,_,m2=run(h,True);co.append([(p[3]-.1)/h**2,(q[3]-.1)/h**2,(p[3]-q[3])/(2*h**2)]);marg.append(min(m1,m2)-.05)
co=np.array(co)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(1,2,figsize=(8.5,3.0),layout='constrained')
ax[0].plot(hs,co[:,0],'o-',label='forward / area',color='#167c80')
ax[0].plot(hs,co[:,1],'s-',label='reverse / area',color='#bb7050')
ax[0].plot(hs,co[:,2],'D--',label='paired estimator',color='#283c60')
ax[0].axhline(104/225,ls=':',color='black',label='104/225')
ax[0].set_xlabel('loop side length');ax[0].set_ylabel('signed readout / area');ax[0].legend(frameon=False,fontsize=8)
ax[1].plot(hs,marg,'o-',color='#517149');ax[1].axhline(0,color='black',lw=.8)
ax[1].set_xlabel('loop side length');ax[1].set_ylabel('minimum sampled safety margin')
fig.savefig('kinetic_fisher_loop_v24.png',dpi=200)
