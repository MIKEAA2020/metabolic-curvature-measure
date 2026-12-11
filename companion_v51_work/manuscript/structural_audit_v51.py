#!/usr/bin/env python3
"""Read-only structural audit of companion_categorical_v51.tex and its \\input files.

Run from this directory:

    python3 structural_audit_v51.py

Reports: label/reference resolution, label-vs-environment coherence, wrong-type
`\\ref`s, citation coverage against the .bib, missing figure files, and level-1
sections that land in the \\appendix region. Prints JSON; writes nothing.
"""
import re, os, json, collections

TEX    = 'companion_categorical_v51.tex'
INPUTS = ['dynamical_tracking_bridge.tex', 'sweeping_wellposed_bridge.tex', 'raf_channel_bridge.tex', 'selector_complete_bridge.tex', 'exact_feasible_bridge.tex', 'selected_path_certificate.tex', 'nearoptimal_selection_certificate.tex', 'anchor_robustness_bridge.tex', 'global_outer_certificate_bridge.tex', 'stoichiometric_propagation_bridge.tex', 'exact_branch_certificate_bridge.tex', 'exact_first_optima_bridge.tex', 'optimal_face_connection.tex', 'asymmetric_optimal_face_bridge.tex', 'global_selector_sign_bridge.tex', 'direct_endpoint_sign_v47.tex', 'joint_tolerance_sign_v48.tex', 'global_selector_tracking_v49.tex', 'audit_closure_v50.tex', 'all_times_viability_bridge.tex', 'condition_dependent_evidence_v51.tex']
BIB    = 'companion_refs_v51.bib'
PREF   = {'theorem':'thm','proposition':'prop','lemma':'lem','corollary':'cor',
          'definition':'def','construction':'con','conjecture':'conj',
          'remark':'rem','assumption':'ass','computationalresult':'result'}
NAMES  = {k: k.capitalize() for k in PREF}


def nocomment(s):
    return re.sub(r'(?<!\\)%.*', '', s)


def parse_envs(text):
    L = text.split('\n'); stack = []; out = []
    for ln, line in enumerate(L, 1):
        for m in re.finditer(r'\\(begin|end)\{(\w+)\}', line):
            kind, env = m.group(1), m.group(2)
            if kind == 'begin':
                stack.append((env, ln))
            elif stack and stack[-1][0] == env:
                env0, bl = stack.pop()
                body = '\n'.join(L[bl-1:ln])
                lm = re.search(r'\\label\{([^}]+)\}', body)
                out.append(dict(env=env0, begin=bl, end=ln, body=body,
                                label=lm.group(1) if lm else None))
    return sorted(out, key=lambda d: d['begin'])


def main():
    src = nocomment(open(TEX, encoding='utf-8').read())
    L = src.split('\n')
    inc = {f: nocomment(open(f, encoding='utf-8').read())
           for f in INPUTS if os.path.exists(f)}
    allsrc = src + '\n' + '\n'.join(inc.values())
    all_lines = allsrc.split('\n')
    R = collections.OrderedDict()

    labs = {}
    for f, t in [('main', src)] + list(inc.items()):
        for i, l in enumerate(t.split('\n'), 1):
            for m in re.finditer(r'\\label\{([^}]+)\}', l):
                labs[m.group(1)] = (f, i)
    refs = collections.Counter()
    for m in re.finditer(r'\\(?:ref|eqref|autoref|cref)\{([^}]*)\}', allsrc):
        for p in m.group(1).split(','):
            refs[p.strip()] += 1

    R['lines'] = len(L)
    R['labels'] = len(labs)
    R['refs'] = sum(refs.values())
    R['missing_refs'] = sorted(r for r in refs if r not in labs)
    orph = sorted(k for k in labs if refs.get(k, 0) == 0)
    R['orphan_labels'] = len(orph)
    R['orphan_by_kind'] = dict(collections.Counter(k.split(':')[0] for k in orph))
    R['orphan_examples'] = orph[:15]

    E = [e for e in parse_envs(allsrc) if e['env'] in PREF]
    R['env_counts'] = dict(collections.Counter(e['env'] for e in E))
    mism, late = [], 0
    for e in E:
        if not e['label']:
            mism.append((e['begin'], e['env'], 'NO LABEL'))
            continue
        pre = e['label'].split(':')[0]
        if pre != PREF[e['env']]:
            mism.append((e['begin'], e['env'], e['label'], 'expects ' + PREF[e['env']] + ': '))
        if '\\label' not in e['body'].split('\n')[0]:
            late += 1
    R['label_type_mismatch'] = mism
    R['label_not_on_begin_line'] = late

    envof = {e['label']: e['env'] for e in E if e['label']}
    wrong = []
    for i, l in enumerate(all_lines, 1):
        for m in re.finditer(r'\b(Theorem|Proposition|Lemma|Corollary|Definition|Construction|'
                             r'Conjecture|Remark|Assumption)s?\s*(?:~|\\,)?\s*\\ref\{([^}]+)\}', l):
            w, lab = m.group(1), m.group(2).strip()
            if lab in envof and NAMES[envof[lab]] != w:
                wrong.append((i, w, lab, NAMES[envof[lab]]))
    R['wrong_type_refs'] = wrong

    noprof, deferred = [], []
    for e in E:
        if e['env'] not in ('theorem', 'proposition', 'lemma', 'corollary'):
            continue
        j = e['end']
        while j < len(all_lines) and all_lines[j].strip() == '':
            j += 1
        nxt = all_lines[j] if j < len(all_lines) else ''
        if nxt.lstrip().startswith('\\begin{proof}'):
            continue
        ctx = '\n'.join(all_lines[j:j+3])
        if 'deferred' in ctx.lower() and 'Appendix' in ctx:
            deferred.append((e['begin'], e['env'], e['label']))
        else:
            noprof.append((e['begin'], e['env'], e['label'], nxt.strip()[:48]))
    R['theorem_like_without_proof'] = noprof
    R['proof_deferred'] = deferred

    cites = {k.strip() for m in re.finditer(r'\\cite[a-zA-Z]*\{([^}]*)\}', allsrc)
             for k in m.group(1).split(',')}
    bkeys = set(re.findall(r'@\w+\s*\{\s*([^,\s]+)\s*,', open(BIB, encoding='utf-8').read()))
    R['cited_not_in_bib'] = sorted(cites - bkeys)
    R['bib_not_cited'] = sorted(bkeys - cites)

    R['figures_missing'] = [f for f in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}', src)
                            if not os.path.exists(f)]

    ap = src.find('\\appendix')
    R['appendix_line'] = src[:ap].count('\n') + 1 if ap >= 0 else None
    reg = []
    if ap >= 0:
        for l in L[src[:ap].count('\n'):]:
            m = re.match(r'\\section\*?\{([^}]*)\}', l)
            if m:
                reg.append(dict(title=m.group(1)[:55],
                                starred=l.startswith('\\section*')))
    for f, t in inc.items():
        for l in t.split('\n'):
            m = re.match(r'\\section\{(.*)', l)
            if m:
                reg.append(dict(title=m.group(1)[:55], via=f))
    R['level1_in_appendix_region'] = reg

    print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main()
