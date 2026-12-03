"""Independent Ito-grid simulation of the Brownian open-path expansion."""
import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
rng=np.random.default_rng(245113);N=24000;steps=1500;dt=1/steps;block=1000
all_g=[];all_a=[]
for b in range(N//block):
 x=np.zeros(block);y=np.zeros(block);g=np.zeros(block);area=np.zeros(block)
 for j in range(steps):
  t=j*dt;cx=np.cos(2*np.pi*t);sy=np.sin(2*np.pi*t);dx=rng.normal(0,np.sqrt(dt),block);dy=rng.normal(0,np.sqrt(dt),block)
  g+=.5*(cx*dy-sy*dx)+np.pi*(x*cx+y*sy)*dt
  area+=.5*(x*dy-y*dx);x+=dx;y+=dy
 all_g.extend(g);all_a.extend(area)
g=np.array(all_g);z=np.array(all_a); print('N',N,'steps',steps,'Var linear',np.var(g),'expected 1.25','Var area',np.var(z),'expected .25','cov',np.cov(g,z)[0,1])
assert abs(np.var(g)-1.25)<.06 and abs(np.var(z)-.25)<.02 and abs(np.cov(g,z)[0,1])<.025
nu=.1
for a in [.005,.02,.1,.3,1]:
 sample=np.sqrt(nu*a)*a*g+nu*a*z;expected=np.sqrt(1.25*nu*a**3+.25*nu**2*a*a)
 print('a',a,'empirical std',np.std(sample),'theory',expected,'relative_error',abs(np.std(sample)/expected-1));assert abs(np.std(sample)/expected-1)<.05
a=np.geomspace(.001,1.5,500);first=np.sqrt(5*nu)/2*a**1.5;second=nu/2*a;total=np.hypot(first,second)
fig,ax=plt.subplots(figsize=(7.5,4.7));ax.loglog(a,total,color='#172d48',lw=2.5,label='Total standard deviation (exact)');ax.loglog(a,first,'--',color='#d66134',lw=2,label='First-chaos standard deviation');ax.loglog(a,second,':',color='#167d79',lw=2.5,label='Lévy-area standard deviation');ax.axvline(nu/5,color='#777',lw=1);ax.text(nu/5*1.09,2.4e-4,'crossover  a = ν/5',rotation=90,fontsize=9);ax.set(xlabel='Amplitude a',ylabel='Standard deviation',title='Open Brownian path: exact fluctuation scales (ν = 0.1)');ax.grid(True,which='both',alpha=.18);ax.legend(fontsize=8,loc='upper left');fig.tight_layout();fig.savefig(Path(__file__).resolve().parents[1]/'stochastic_area_v17.png',dpi=180)
