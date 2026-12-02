#!/usr/bin/env python3
"""Index every non-comment manuscript line containing numeric literals.

The output is a coverage inventory, not a claim that every line has been
independently reproduced. Exact unresolved links are marked explicitly.
"""
from __future__ import annotations
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
src = ROOT / "journal_manuscript_v37_audit_implemented.tex"
text = src.read_text().splitlines()
num_re = re.compile(r"(?<![A-Za-z])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][+-]?\d+)?%?")
section_re = re.compile(r"\\(?:section|subsection|subsubsection|paragraph)\*?(?:\[[^\]]*\])?\{(.*?)(?:\}|\\label)")
commit = "c796b8907a00f36f4e951e5ce749a48ad583b92a"

# Broad but explicit analysis-to-source routing. A range-level anchor is not
# the same as a completed number/key audit; see the status field.
routes = [
 (294,314,"Abstract claims","download/deepseek_bridge/v5_e24_recalibration.json; download/novelty_v20_e27_schmidt_replication_results.json","claim-group index exists; exact joins/fields are itemized in V37_NUMBER_CROSSWALK.csv"),
 (315,399,"Introduction claims","various result artifacts listed in V37_NUMBER_CROSSWALK.csv","repeated claims; exact per-number links not all entered"),
 (400,640,"Definitions / score construction","journal_manuscript_v37_audit_implemented.tex (definitions and displayed identities)","symbolic definitions; no external numerical result"),
 (641,918,"Value-function and measure theory","journal_manuscript_v37_audit_implemented.tex (propositions/proofs); relevant certificate artifacts in principal map","proof-derived or example values; individual demo outputs still require exact links"),
 (919,1021,"Worked example and V1 cut","download/deepseek_bridge/v1_value_function.json; scripts/deepseek_bridge_report_content.py; certificate artifacts in principal map","artifact family identified; individual key/source check remains"),
 (1022,1224,"M1 sweeps and reaction localization","scripts/m1_active_set_curvature.py; download/m1_m3/m1_summary.json; download/m1_m3/m1_points_*.csv; download/v17_insight_substantiation.json","source family pinned; each percentage/test not independently re-derived in v37"),
 (1225,1300,"M3 double-knockout and order analysis","scripts/m3_epistasis_path_dependence.py; download/m1_m3/m3_summary.json; download/m1_m3/m3_pairs.csv; download/m1_m3/m3_path.csv; download/v17_insight_substantiation.json","source family pinned; exact per-number joins remain for full release audit"),
 (1301,1343,"V1/V6 value-flux and event diagnostics","download/deepseek_bridge/v1_value_function.json; scripts/deepseek_bridge_report_content.py; download/deepseek_bridge/v6_layer_decision.json; workspace certificate and event-ledger artifacts","some ratio denominators/derived joins remain script-level; not a fresh full rerun"),
 (1344,1384,"E22 panel and GPR census","scripts/novelty_v15_reaction_sampling_e22.py; download/novelty_v15_reaction_sampling_e22.csv; download/novelty_v15_reaction_sampling_e22_results.json; download/deepseek_bridge/v6_layer_decision.csv","direct panel inputs; 435/433/424 joins checked on commit-pinned CSVs"),
 (1385,1400,"E23 multicondition panel","scripts/novelty_v16_multicondition_e23.py; download/novelty_v16_multicondition_e23.csv; download/novelty_v16_multicondition_e23_results.json","source family present; individual values not freshly re-derived here"),
 (1401,1482,"Primary E24/V5 association and covariate sensitivities","scripts/novelty_v17_option_a_e24.py; download/novelty_v17_option_a_e24.csv; download/novelty_v17_option_a_e24_results.json; download/deepseek_bridge/v5_e24_recalibration.json; download/deepseek_bridge/v6_layer_decision.json","primary and multiplicity calculations pinned; remaining model/row joins need exact audit"),
 (1483,1602,"Regulon and operon analyses","scripts/v17_frag_anatomy.tex; scripts/v17_insight_substantiation.py; download/v17_insight_substantiation.json; data/precise/data/TRN.csv","known score-join/output provenance gap remains"),
 (1603,1801,"V6 layer/path diagnostics and certificates","download/deepseek_bridge/v6_layer_decision.json; workspace v6 certificate/path scripts and JSONs; audit_package/reaction_D2_event_ledger_8x.csv","source families mapped; exact complete input freeze and some joins remain"),
 (1802,1848,"V7 trajectory robustness","scripts/v7_path_robustness.py; download/deepseek_bridge/v7_path_robustness.json; download/deepseek_bridge/v7_path_robustness.csv","path results mapped; P1/P2 adjusted p-values rely on rounded manuscript p-values"),
 (1849,1925,"V8 tie-break robustness","scripts/v8_tiebreak_robustness.py; download/deepseek_bridge/v8_tiebreak_robustness.json; download/deepseek_bridge/v8_tiebreak_robustness.csv","source family mapped; full independent rerun pending"),
 (1926,2036,"E32 event-measure stabilization","scripts/e32_event_measure_stabilization.py; download/deepseek_bridge/e32_event_measure_stabilization.json; download/deepseek_bridge/e32_event_measure_stabilization.csv","source family mapped; exact value-by-value audit pending"),
 (2037,2098,"E25/E26/E27 cross-study and protein results","download/novelty_v18_e25_platform_class_results.json; download/novelty_v19_e26_protein_abundance_results.json; download/novelty_v20_e27_schmidt_replication_results.json; workspace transfer tables","source families mapped; per-outcome join audit pending"),
 (2099,2318,"Discussion restatements and literature identifiers","corresponding computational/result sections above; cited literature for external values","mostly restatements or literature identifiers; verify against cited result locations"),
 (2319,2550,"Methods / protocol and provenance","analysis scripts and source datasets named in text; data/m3d/README.md; data/precise/data/*","protocol constants and dataset-size claims; full input checksum inventory remains open"),
 (2551,2621,"Supplementary Tables S1–S3","download/m1_m3/m1_summary.json; E22/V6 CSVs; v17/V5 frozen multiplicity inputs","S1/S2 targeted values verified; S3 recalculation recorded in V37_MULTIPLICITY_AUDIT.csv"),
 (2622,3010,"Appendix refinement-resolution examples","journal_manuscript_v37_audit_implemented.tex; analytic example/source scripts not all indexed","appendix numerical claims not yet mapped claim by claim"),
 (3011,3513,"Proofs and technical verification values","journal_manuscript_v37_audit_implemented.tex; certificate scripts/JSONs where identified","symbolic proof numbers derive in text; several machine-check outputs need exact source links"),
 (3514,3570,"Availability and declarations","GitHub commit metadata, prior DOI, source/provenance sections","version/status statements; not scientific measurement results"),
]

rows=[]
section="Preamble / front matter"
for i,line in enumerate(text,1):
    if line.lstrip().startswith("%"):
        continue
    m=section_re.search(line)
    if m:
        section=m.group(1)
    toks=num_re.findall(line)
    if not toks:
        continue
    route=next((r for r in routes if r[0] <= i <= r[1]), None)
    if route:
        group,paths,status=route[2],route[3],route[4]
    else:
        group,paths,status="Unrouted", "", "manual classification required"
    # Separate identifiers/typesetting/citations from empirical claims.
    claim_kind="numeric expression/claim line"
    if i < 294 or i in (210,215,227,242,243,266,267,3568):
        claim_kind="front-matter, identifier, citation, or typesetting literal"
        status="not a reported empirical result; retained in exhaustive literal index"
    elif i < 400 and any(x in line for x in ("citep", "citet", "doi", "https://")):
        claim_kind="citation or external identifier"
        status="citation/identifier; not a manuscript-derived data claim"
    rows.append({"line":i,"section_context":section,"route_group":group,
                 "numeric_tokens":";".join(toks),"source_line":line,
                 "artifact_anchor_or_derivation":paths,"mapping_status":status,
                 "repo_snapshot_commit":commit if paths and "workspace" not in paths else "commit pinned for root paths; workspace paths need exact tree resolution"})

out=ROOT/"V37_NUMERIC_LINE_INDEX.csv"
with out.open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
summary={"manuscript":src.name,"sha256":__import__('hashlib').sha256(src.read_bytes()).hexdigest(),
         "commit_reference":commit,"numeric_bearing_noncomment_lines":len(rows),
         "routes":{r[2]:sum(r[0]<=x['line']<=r[1] for x in rows) for r in routes},
         "limitations":"Inventory is exhaustive by numeric-bearing source line, but range-level artifact routing is not a completed exact number/key verification. Rows marked pending remain release-gate gaps."}
(ROOT/"V37_NUMERIC_LINE_INDEX_SUMMARY.json").write_text(json.dumps(summary,indent=2)+"\n")
print(f"Indexed {len(rows)} numeric-bearing lines -> {out}")
for group,n in summary["routes"].items():print(f"{n:4} {group}")
