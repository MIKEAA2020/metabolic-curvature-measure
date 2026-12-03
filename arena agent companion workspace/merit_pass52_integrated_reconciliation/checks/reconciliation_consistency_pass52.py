"""Structural guardrails for the explicitly scoped manuscript reconciliation."""
from pathlib import Path
import re
main=Path('companion_categorical_v21.tex').read_text();supp=Path('illustrative_supplement.tex').read_text()
anchors={
 'global higher descent':'thm:global-feedback-cech-descent',
 'canonical section action':'thm:canonical-optic-section-action',
 'semantic fidelity obstruction':'thm:raf-contraction-fidelity-tradeoff',
 'sector compatibility cost':'thm:projected-sector-compatibility-cost',
 'BA backward history':'thm:ba-posterior-history',
 'fresh-source distinction':'prop:ba-fresh-source-epochs',
 'BA Fisher incompleteness and lift':'prop:ba-fisher-boundary-lift',
 'constraint curvature':'prop:constraint-tangent-curvature',
 'closure score deletion identity':'prop:e14-deletion-identity',
 'Brownian chord':'prop:brownian-chord-closure',
}
for name,label in anchors.items():
 assert len(re.findall(r'\\label\{'+re.escape(label)+r'\}',main))==1, name
 assert len(re.findall(r'\\ref\{'+re.escape(label)+r'\}',main))>=1,name
for text in ['worldview-constrained update','observation-driven feedback','distinct from the','algorithmic single-string distance']:
 assert text in main or text in supp,text
assert 'canonical section-space action discussed in the main manuscript' in supp
assert 'Section~\\ref{sec:hott} states conjectural extensions' not in main
print('Ten cross-interface labels are unique and referenced; supplement distinguishes the section action')
print('These are structural checks, not proof verification or semantic validation.')
