#!/usr/bin/env python3
"""Resolve the b-numbers of the NDH-I and ATP-synthase GPRs to gene names (iML1515 carries names).

Usage: python -I audit_v21_check5.py <iML1515.json>
"""
import json
import re
import sys

m = json.load(open(sys.argv[1], encoding="utf-8"))
names = {g["id"]: g.get("name", "") for g in m["genes"]}
R = {r["id"]: r for r in m["reactions"]}
for rid in ("NADH16pp", "NADH17pp", "ATPS4rpp", "CYTBO3_4pp"):
    r = R.get(rid)
    if not r:
        print(f"[E] {rid}: not in model")
        continue
    genes = sorted(set(re.findall(r"b\d{4}", r["gene_reaction_rule"])))
    print(f"[E] {rid}: {len(genes)} genes")
    for b in genes:
        print(f"      {b} {names.get(b, '?')}")
nuo = sorted((b, n) for b, n in names.items() if n.startswith("nuo"))
print("[E] all genes named nuo* in model:", nuo)
atp = sorted((b, n) for b, n in names.items() if n.startswith("atp"))
print("[E] all genes named atp* in model:", atp)
