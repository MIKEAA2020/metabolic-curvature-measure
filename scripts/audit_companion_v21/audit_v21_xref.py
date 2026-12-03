#!/usr/bin/env python3
"""Cross-reference and wording checks for the companion_categorical_v21 audit.

Usage: python -I audit_v21_xref.py <path-to-txt>
Reads the manuscript as plain text only (no code execution from it).
"""
import collections
import re
import sys

path = sys.argv[1]
with open(path, encoding="utf-8") as fh:
    text = fh.read()
lines = text.split("\n")

# ---------------------------------------------------------------- labels vs refs
labels = collections.defaultdict(list)
for i, ln in enumerate(lines, 1):
    for m in re.finditer(r"\\label\{([^}]*)\}", ln):
        labels[m.group(1)].append(i)
refs = collections.defaultdict(list)
for i, ln in enumerate(lines, 1):
    for m in re.finditer(r"\\(?:ref|eqref|autoref|Cref|cref)\{([^}]*)\}", ln):
        for key in m.group(1).split(","):
            refs[key.strip()].append(i)

print("== labels:", len(labels), " distinct refs:", len(refs))
dups = {k: v for k, v in labels.items() if len(v) > 1}
print("duplicate labels:", dups)
undef = sorted(k for k in refs if k not in labels)
print("UNDEFINED references (label never defined):")
for k in undef:
    print("   ", k, "referenced at lines", refs[k])
unused = sorted(k for k in labels if k not in refs)
print("labels never referenced:", len(unused))
print("   ", unused)

# ---------------------------------------------------------------- environment vs label prefix
env_re = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition|construction|remark|conjecture|example)\}")
lab_re = re.compile(r"\\label\{([^}]*)\}")
cur_env, cur_line = None, None
env_of_label = {}
counts = collections.Counter()
for i, ln in enumerate(lines, 1):
    m = env_re.search(ln)
    if m:
        cur_env, cur_line = m.group(1), i
        counts[cur_env] += 1
    m2 = lab_re.search(ln)
    if m2 and cur_env is not None and i - cur_line <= 3:
        env_of_label[m2.group(1)] = (cur_env, cur_line)
print("environment counts:", dict(counts))
print("label prefix != environment type:")
for k, (env, ln) in env_of_label.items():
    prefix = k.split(":")[0]
    expect = {"theorem": "thm", "proposition": "prop", "lemma": "lem", "corollary": "cor",
              "definition": "def", "construction": "con", "remark": "rem", "conjecture": "conj",
              "example": "ex"}.get(env)
    if expect and prefix != expect:
        print(f"    L{ln}: {env} labelled {k}")
# how is each label named in the referring text ("Proposition~\ref{..}")
kind_words = collections.Counter()
for i, ln in enumerate(lines, 1):
    for m in re.finditer(r"(Theorem|Proposition|Lemma|Corollary|Definition|Remark|Conjecture|Construction|Conventions)s?~\\ref\{([^}]*)\}", ln):
        kind_words[(m.group(1), env_of_label.get(m.group(2), ("?", 0))[0])] += 1
print("word used before \\ref vs actual environment (mismatches only):")
for (w, env), c in sorted(kind_words.items()):
    exp = {"Theorem": "theorem", "Proposition": "proposition", "Lemma": "lemma", "Corollary": "corollary",
           "Definition": "definition", "Remark": "remark", "Conjecture": "conjecture",
           "Construction": "construction"}.get(w)
    if exp != env:
        print("   ", w, "->", env, "x", c)

# ---------------------------------------------------------------- keyword sweeps
print("\n== keyword sweeps (line: text)")
pats = [r"protein", r"constant curvature", r"constant-curvature", r"policy fiber", r"policy fibre",
        r"63\.2", r"seven-chain", r"b0887", r"bioI\b", r"thirteen", r"eight corrupted", r"bioF/bioH",
        r"Claims?~?E\b", r"Claim~E", r"T_\{?\\mathrm\{noncomm\}", r"noncommut", r"q_\{?0\}?=\(0,0,2\)"]
for p in pats:
    rx = re.compile(p)
    hits = [(i, ln.strip()) for i, ln in enumerate(lines, 1) if rx.search(ln)]
    print(f"-- /{p}/ : {len(hits)} hit(s)")
    for i, ln in hits[:12]:
        print(f"   L{i}: {ln[:150]}")
