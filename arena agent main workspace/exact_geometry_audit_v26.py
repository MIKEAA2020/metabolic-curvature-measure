#!/usr/bin/env python3
"""Exact rational combinatorial audit of the two-box cover and reference path."""
from pathlib import Path
from fractions import Fraction as F
import json
ROOT=Path('/home/user');cert=json.loads((ROOT/'v6_glc_o2_lshaped_global_certificate.json').read_text())
def f(x): return F(str(x))
expected={'upper_oxygen':{'q_glc':[F(2),F(7,2),F(5)],'q_o2':[F(37,4),F(125,8),F(22)]},'lower_glucose':{'q_glc':[F(1),F(7,4),F(5,2)],'q_o2':[F(5),F(27,2),F(22)]}}
actual={k:set() for k in expected}
for tr in cert['triangles']:
 qs=tuple((f(q[0]),f(q[1])) for q in tr['vertices']);actual[tr['region']].add(tuple(sorted(qs)))
constructed={}
for name,c in expected.items():
 tris=set();gs=c['q_glc'];os=c['q_o2']
 for i in range(len(gs)-1):
  for j in range(len(os)-1):
   p00=(gs[i],os[j]);p10=(gs[i+1],os[j]);p01=(gs[i],os[j+1]);p11=(gs[i+1],os[j+1])
   tris.add(tuple(sorted((p00,p10,p11))));tris.add(tuple(sorted((p00,p11,p01))))
 constructed[name]=tris
triangles_exact=all(actual[k]==constructed[k] for k in expected)
# Exact reference path from the locked eight anchor coordinates.
path=[(F(5),F(22)),(F(21,5),F(37,2)),(F(17,5),F(15)),(F(27,10),F(12)),(F(2),F(9)),(F(3,2),F(7)),(F(6,5),F(11,2)),(F(1),F(5))]
boxes=[(F(2),F(5),F(37,4),F(22)),(F(1),F(5,2),F(5),F(22))]
def inside(q):return any(x0<=q[0]<=x1 and y0<=q[1]<=y1 for x0,x1,y0,y1 in boxes)
segments=[];path_ok=True
for k,(a,b) in enumerate(zip(path[:-1],path[1:])):
 ts={F(0),F(1)}
 for boundary in [F(1),F(2),F(5,2),F(5)]:
  if b[0]!=a[0]:
   t=(boundary-a[0])/(b[0]-a[0])
   if 0<t<1:ts.add(t)
 for boundary in [F(5),F(37,4),F(22)]:
  if b[1]!=a[1]:
   t=(boundary-a[1])/(b[1]-a[1])
   if 0<t<1:ts.add(t)
 ts=sorted(ts)
 for t0,t1 in zip(ts[:-1],ts[1:]):
  tm=(t0+t1)/2;q=(a[0]+(b[0]-a[0])*tm,a[1]+(b[1]-a[1])*tm);ok=inside(q);path_ok &= ok
  segments.append({'path_segment':k,'t0':str(t0),'t1':str(t1),'midpoint_in_union':ok})
path_ok &= all(inside(q) for q in path)
out={'claim_tier':'verified (exact combinatorial geometry)','domain_boxes_rational':[[str(x) for x in b] for b in boxes],'triangle_tiling_exact':triangles_exact,'expected_triangle_counts':{k:len(v) for k,v in constructed.items()},'actual_triangle_counts':{k:len(v) for k,v in actual.items()},'reference_path_exact_segment_coverage':path_ok,'n_subsegments':len(segments),'all_path_anchors_inside':all(inside(q) for q in path),'segments':segments}
(ROOT/'v6_glc_o2_exact_geometry_audit_v26.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='segments'},indent=2))
if not triangles_exact or not path_ok: raise SystemExit('exact geometry audit failed')
