from pathlib import Path
import re, ast
main=Path('companion_categorical_v18.tex').read_text();supp=Path('illustrative_supplement.tex').read_text();old=Path('/home/user/companion_v17/companion_categorical_v17.tex').read_text()
def labels(s):return re.findall(r'\\label\{([^}]+)\}',s)
def refs(s):return re.findall(r'\\(?:ref|eqref|autoref|cref|Cref)\*?\{([^}]+)\}',s)
for name,s in [('main',main),('supplement',supp)]:
 L=labels(s); missing=sorted(set(refs(s))-set(L));dups=sorted({x for x in L if L.count(x)>1});print(name,'labels',len(L),'missing refs',missing,'duplicate labels',dups);assert not missing and not dups
oldlabels=set(labels(old));newlabels=set(labels(main));supplabels=set(labels(supp));moved=sorted(oldlabels-newlabels);missing=[x for x in moved if x not in supplabels];print('labels moved to supplement',moved,'unpreserved',missing);assert not missing
# Historical reconciliation anchor inventory remains in main.
checker=Path('/home/user/companion_v17/checks/reconciliation_completion.py').read_text();tree=ast.parse(checker);item=next(x for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='labels' for t in x.targets));anchors=ast.literal_eval(item.value);absent=[x for x in anchors if x not in newlabels];print('historical reconciliation anchors',len(anchors),'missing',absent);assert not absent
figs=[x for x in labels(main) if x.startswith('fig:')];un=[x for x in figs if x not in refs(main)];print('main figures',len(figs),'unreferenced',un);assert not un
for f in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',main):assert Path(f).exists(),f
assert '\\texttt{illustrative\\_supplement.pdf}' in main
assert 'not derived from the deposited M4a optimization' in supp
print('selected illustrative pieces are separately signposted; no check here establishes submission readiness')
