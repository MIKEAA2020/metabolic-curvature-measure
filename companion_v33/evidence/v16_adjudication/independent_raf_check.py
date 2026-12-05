"""Re-enumerate manuscript RAFs using food-reachability, independently of deposited code."""
import itertools,csv
from pathlib import Path
P=Path(__file__).resolve().parent/'artifacts'; FOOD={'a','b'}
R=[('ab','c','de'),('ac','d','c'),('bd','e','cd'),('cd','f','e'),('ad','g','c'),('fg','h','ce'),('bf','i','dg'),('gh','j','ei'),('hi','k','jc'),('jk','l','fg'),('kl','m','hi')]
R=[(set(x),set(y),set(z)) for x,y,z in R]
def closure(S):
 c=set(FOOD)
 while True:
  new=c|set().union(*(R[i][1] for i in S if R[i][0]<=c))
  if new==c:return c
  c=new
def is_raf(S):
 c=closure(S)
 return bool(S) and all(R[i][0]<=c and bool(R[i][2]&c) for i in S)
def weak(S):
 c=FOOD|set().union(*(R[i][1] for i in S))
 return bool(S) and all(R[i][0]<=c and R[i][2]&c for i in S)
def enum(n):
 return [frozenset(s) for k in range(1,n+1) for s in itertools.combinations(range(n),k)]
def edges(rs):
 return {(u,v) for u in rs for v in rs if u<v and not any(u<w<v for w in rs)}
def load_nodes(file):
 with (P/file).open(newline='') as f: return {row['node']:frozenset(int(x.strip()[1:])-1 for x in row['reactions'].split(',')) for row in csv.DictReader(f)}
def load_edges(file,ns):
 with (P/file).open(newline='') as f:return {(ns[r['source']],ns[r['target']]) for r in csv.DictReader(f)}
for n,prefix in [(5,'inverse_limit_raf'),(11,'inverse_limit_raf_extended')]:
 allsets=enum(n);rs=[s for s in allsets if is_raf(s)];es=edges(rs);nodes=load_nodes(prefix+'_results.csv'); archived_edges=load_edges(prefix+'_hasse_edges.csv',nodes)
 false=[s for s in allsets if weak(s) and not is_raf(s)];dif1=set(rs)-set(nodes.values());dif2=set(nodes.values())-set(rs)
 print('n=',n,'subsets=',len(allsets),'RAFs=',len(rs),'covers=',len(es),'deposited_node_match=',not dif1 and not dif2,'deposited_edge_match=',es==archived_edges,'weak_extra=',len(false))
 print('union closed=',all(u|v in rs for u in rs for v in rs),'maximal=', [sorted(i+1 for i in s) for s in rs if not any(s<t for t in rs)])
 if false: print('first weak-only example=',sorted(i+1 for i in false[0]))
