#!/usr/bin/env python3
"""Count verdict codes of the statement table by region of the manuscript.

Usage: python -I audit_v21_region_count.py <verdict_table.md> <start_line>
"""
import collections
import sys

start = int(sys.argv[2])
counts = collections.Counter()
total = 0
for line in open(sys.argv[1], encoding="utf-8"):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) != 5 or not cells[0].isdigit():
        continue
    if int(cells[0]) >= start:
        counts[cells[3]] += 1
        total += 1
print("statements at or after line", start, ":", total, dict(counts))
