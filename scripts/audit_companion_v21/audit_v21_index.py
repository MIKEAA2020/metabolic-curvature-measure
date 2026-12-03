#!/usr/bin/env python3
"""Index of statement environments in the manuscript (label, type, line, title).

Usage: python -I audit_v21_index.py <path-to-txt>
"""
import re
import sys

with open(sys.argv[1], encoding="utf-8") as fh:
    lines = fh.read().split("\n")
env_re = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition|construction|remark|conjecture)\}(\[(.*)\])?")
lab_re = re.compile(r"\\label\{([^}]*)\}")
sec_re = re.compile(r"\\(sub)*section\{")
count = {}
cur_sec = ""
i = 0
while i < len(lines):
    ln = lines[i]
    if sec_re.search(ln):
        cur_sec = ln.strip()[:70]
    m = env_re.search(ln)
    if m:
        env, title = m.group(1), m.group(3)
        # title may continue on the next line, label within the next 3 lines
        block = " ".join(x.strip() for x in lines[i:i + 4])
        if title is None:
            t = re.search(r"\[(.*?)\]", block)
            title = t.group(1) if t else ""
        l = lab_re.search(block)
        label = l.group(1) if l else "(no label)"
        if not env.startswith("remark"):
            count[env] = count.get(env, 0) + 1
            print(f"{i+1}\t{env}\t{label}\t{title[:95]}")
        i += 4
        continue
    i += 1
print("COUNTS", count, "total", sum(count.values()), file=sys.stderr)
