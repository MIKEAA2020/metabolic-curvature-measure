"""Plot archived-model adjustment calculations; not experimental measurements."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
z=json.loads(Path('metabolic_loop_results.json').read_text());fig,ax=plt.subplots(1,2,figsize=(8.5,3.05),layout='constrained')
for pair,title in [(('b0722','b2283'),'sdhD / nuoG'),(('b1852','b2029'),'zwf / gnd')]:
 for method,style in [('L1','o-'),('L2','s--')]:
  rows=sorted([r for r in z if tuple(r['pair'])==pair and r['method']==method and 'error' not in r],key=lambda r:r['eps']); lab=title+' '+method
  ax[0].plot([r['eps'] for r in rows],[r['signed_biomass_difference'] for r in rows],style,label=lab)
  ax[1].plot([r['eps'] for r in rows],[r['model_margin_min'] for r in rows],style,label=lab)
ax[0].axhline(0,color='black',lw=.7);ax[0].set_xlabel('selected knockdown depth ε');ax[0].set_ylabel('forward − reverse biomass flux');ax[0].legend(frameon=False,fontsize=7)
ax[1].axhline(0,color='black',lw=.7);ax[1].set_xlabel('selected knockdown depth ε');ax[1].set_ylabel('minimum discrete-state margin')
fig.savefig('../metabolic_closed_loop_v25.png',dpi=220)
