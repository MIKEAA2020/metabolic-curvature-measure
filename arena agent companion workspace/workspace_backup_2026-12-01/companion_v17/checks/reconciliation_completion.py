from pathlib import Path
import re
s=Path('companion_categorical_v17.tex').read_text();r=Path('RECONCILIATION_COMPLETION_REPORT.md').read_text()
labels=['def:stcon','thm:2cat-gluing','thm:stratified-holonomy','rem:application-wall-observables','thm:composition','def:realization','thm:unconditional-banach','thm:explicit-feedback-zeno','rem:cloud-vs-fixed','thm:smooth-envelope','rem:smooth-envelope-numeric','def:raf','sec:terminal-coalgebra','thm:maxraf-terminal','app:terminal-coalgebra','def:autopoiesis-phase3','rem:phase3-operational','def:persistent-homology-contractibility','prop:poincare-averaging','rem:poincare-averaging','rem:projected-certificates','sec:hij-provenance','prop:sqrt','rem:n3-n4','prop:closure-viability','thm:smallloop','prop:horizontal-path-margin','rem:pathwise','prop:raf-zeno-bound','rem:raf-zeno-verification','sec:network-keio','def:cptp','def:lindbladian','def:optic','rem:optic-strict','thm:optic-set-normal-form','rem:adapter-image']
missing=[x for x in labels if '\\label{'+x+'}' not in s];print('mapped anchors',len(labels),'missing',missing);assert not missing
figs=re.findall(r'\\label\{(fig:[^}]+)\}',s);un=[x for x in figs if not re.search(r'\\(?:ref|autoref|cref|Cref|eqref)\{'+re.escape(x)+r'\}',s)];print('figures',len(figs),'unreferenced',un);assert not un
assert 'Remark~\\ref{rem:km-instantiation} separately verifies' in s
prior=Path('PRIOR_WORK_RECONCILIATION.md').read_text()
items=re.findall(r'^\d+\. \*\*',prior,re.M);print('prior top-level priority topics',len(items));assert len(items)==13
print('audit and report saved; these checks establish anchors and references only')
