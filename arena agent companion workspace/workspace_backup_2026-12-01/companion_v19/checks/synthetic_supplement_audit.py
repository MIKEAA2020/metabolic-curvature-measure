from pathlib import Path
import re,ast
main=Path('companion_categorical_v19.tex').read_text();supp=Path('illustrative_supplement.tex').read_text();old=Path('/home/user/companion_v18/companion_categorical_v18.tex').read_text()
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
start=old.index('\\subsection{Explicit instantiation of the seven forward maps}');end=old.index('\\subsection{Projected depolarizing contraction and feedback models}',start);chunk=old[start:end]
chunk=chunk.replace('\\subsection{Explicit instantiation of the seven forward maps}','\\section{Selected seven-map contraction illustration}',1)
chunk=chunk.replace('the six contracting optics: RAF, IFS,\nNoether, perturbation, WCIG, $n=3$ Fisher--Rao','six contracting maps given domain labels for illustration only').replace('the expansion optic\n($i=2$, RPSI)','the expansion map\n($i=2$, historically labelled RPSI)').replace('closed convex subset $\\mathcal K \\subseteq X$.','nonempty closed convex subset $\\mathcal K \\subseteq X$.').replace('\\cite{banach1922}','')
assert chunk in supp
start=old.index('\\begin{remark}[A simplicial toy calculation]');end=old.index('\\subsection{Proposed higher-categorical directions}',start);assert old[start:end] in supp
print('selected seven-map block and simplicial remark preserved in supplement subject to documented scope/citation/nonempty edits')
assert '\\texttt{illustrative\\_supplement.pdf}' in main
print('this is a structural reference audit, not a complete mathematical or merit verification')
