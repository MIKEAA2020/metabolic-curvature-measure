#!/usr/bin/env python3
"""Markdown integrity check for the audit report: table column counts, placeholders, verdict tallies.

Usage: python -I audit_v21_mdcheck.py <report.md>
A table row is malformed when its number of cells differs from the separator line of its table
(this catches absolute-value bars or other pipe characters inside a cell).
"""
import collections
import re
import sys

lines = open(sys.argv[1], encoding="utf-8").read().split("\n")
bad = []
tables = 0
i = 0
while i < len(lines):
    if lines[i].startswith("|") and i + 1 < len(lines) and re.fullmatch(r"\|(\s*-+\s*\|)+", lines[i + 1]):
        tables += 1
        ncol = lines[i + 1].count("|") - 1
        j = i
        while j < len(lines) and lines[j].startswith("|"):
            if lines[j].count("|") - 1 != ncol:
                bad.append((j + 1, lines[j].count("|") - 1, ncol))
            j += 1
        i = j
    else:
        i += 1
print("tables:", tables)
print("malformed rows (line, cells, expected):", bad)

text = "\n".join(lines)
for pat in ("TODO", "XXX", "TBD", "FIXME", "待补充", "【", "undefined", "NaN"):
    hits = [n + 1 for n, l in enumerate(lines) if pat in l]
    if hits:
        print("placeholder hit", repr(pat), "lines", hits)
print("placeholder scan done")

verdicts = collections.Counter()
for l in lines:
    m = re.match(r"\| (\d+) \| \w+ `([^`]+)` \| .* \| ([VCDHO]) \| ", l)
    if m:
        verdicts[m.group(3)] += 1
print("verdict rows:", sum(verdicts.values()), dict(verdicts))
print("findings:", re.findall(r"^#### (A\d)\.", text, flags=re.M))
