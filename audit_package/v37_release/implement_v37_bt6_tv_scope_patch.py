#!/usr/bin/env python3
"""Narrow the BT6 finite-mesh range to its pinned single-function experiment."""
from pathlib import Path
import hashlib
p=Path(__file__).resolve().parent/'journal_manuscript_v37_audit_implemented.tex'
s=p.read_text();expected='81d714bfa4efa5e1bd993b9a2373a233841aa9e986bc8b8e81d05a34d122ef4a'
actual=hashlib.sha256(s.encode()).hexdigest()
if actual!=expected:raise SystemExit(f'Expected pre-BT6 source {expected}, got {actual}; no write performed')
old='''and for generic smooth maps $3.6$--$4.4$.
Total-variation convergence fails generically --- including under
convexity --- while weak convergence holds at rate $O(h^2)$ throughout.'''
new='''and for one additional smooth test function
$u(x,y)=\\sin(\\pi x)\\sin(\\pi y)+0.3(x^2+y^2)$, the finite BT6
battery reports entrywise TV ratios $3.62$--$4.39$ over
$n=16,32,64,128,256$ on aligned and $0.22h$-jittered meshes. The
script and archived data use a $1201\\times1201$ grid-quadrature
denominator for the smooth entrywise norm. This is a finite-mesh
observation for that function and those two mesh families, not a
generic or asymptotic range. These examples show that TV convergence
can fail, including under convexity; weak convergence remains the
separately stated result under its mesh hypotheses.'''
if s.count(old)!=1:raise SystemExit('BT6 remark anchor drift')
s=s.replace(old,new)
old='''generic smooth maps $3.6$--$4.4$, including convex data). In the'''
new='''the finite BT6 single-function aligned/jittered range is recorded
there). In the'''
if s.count(old)!=1:raise SystemExit('BT6 proof anchor drift')
s=s.replace(old,new);p.write_text(s)
print('Applied BT6 scope qualification.');print('source_sha256='+hashlib.sha256(s.encode()).hexdigest())
