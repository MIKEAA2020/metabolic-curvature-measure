#!/usr/bin/env python3
"""Gene-identifier and biotin-GPR comparison for the two deposited models.

Usage: python -I audit_v21_check4.py <iJO1366.json> <iML1515.json>
Model files are data only.
"""
import json
import re
import sys

ijo = json.load(open(sys.argv[1], encoding="utf-8"))
iml = json.load(open(sys.argv[2], encoding="utf-8"))
bnum = re.compile(r"^b\d{4}$")
for tag, m in (("iJO1366", ijo), ("iML1515", iml)):
    odd = [g["id"] for g in m["genes"] if not bnum.match(g["id"])]
    print(f"[D] {tag}: genes {len(m['genes'])}, non-b-number ids: {odd}")
    for g in m["genes"]:
        if "bio" in g.get("name", "").lower():
            print(f"[D] {tag} gene with 'bio' in name: {g['id']} {g.get('name')}")
    for r in m["reactions"]:
        if "biotin" in r["name"].lower():
            print(f"[D] {tag} biotin reaction {r['id']} | {r['name']} | GPR {r['gene_reaction_rule']}")
