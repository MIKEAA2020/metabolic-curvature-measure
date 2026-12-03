from pathlib import Path
import re,ast
main=Path('companion_categorical_v20.tex').read_text();supp=Path('illustrative_supplement.tex').read_text();old=Path('/home/user/companion_v19/companion_categorical_v19.tex').read_text()
def labels(s):return re.findall(r'\\label\{([^}]+)\}',s)
def refs(s):return re.findall(r'\\(?:ref|eqref|autoref|cref|Cref)\*?\{([^}]+)\}',s)
for name,s in [('main',main),('supplement',supp)]:
 L=labels(s);missing=sorted(set(refs(s))-set(L));dups=sorted({x for x in L if L.count(x)>1});print(name,'labels',len(L),'missing refs',missing,'duplicate labels',dups);assert not missing and not dups
new=set(labels(main));sl=set(labels(supp));moved=sorted(set(labels(old))-new);lost=[x for x in moved if x not in sl];print('newly moved labels',moved,'not in supplement',lost);assert not lost
checker=Path('/home/user/companion_v17/checks/reconciliation_completion.py').read_text();tree=ast.parse(checker);item=next(x for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='labels' for t in x.targets));anchors=ast.literal_eval(item.value)
absent=[x for x in anchors if x not in new|sl];print('historical reconciliation anchors',len(anchors),'main',sum(x in new for x in anchors),'supplement only',[x for x in anchors if x not in new and x in sl],'missing',absent);assert not absent
for name,s in [('main',main),('supplement',supp)]:
 figs=[x for x in labels(s) if x.startswith('fig:')];un=[x for x in figs if x not in refs(s)];print(name,'figures',len(figs),'unreferenced',un);assert not un
 for f in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',s):assert Path(f).exists(),f

assert "\\texttt{illustrative\\_supplement.pdf}" in main
print("Structural checks only, not a full merit or proof audit")
