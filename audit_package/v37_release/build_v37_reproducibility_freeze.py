#!/usr/bin/env python3
"""Write the bounded SHA-256 inventory for this v37 score-join/372-triage increment."""
from pathlib import Path
import hashlib
R=Path(__file__).resolve().parent
files=[
'journal_manuscript_v37_audit_implemented.tex','journal_manuscript_v37_audit_implemented.pdf','V37_NUMBER_CROSSWALK.csv','V37_BUILD_INPUTS_SHA256.txt','V37_LATEST_VALIDATION_LOG.txt','REVISION_v37_IMPLEMENTATION_NOTES.md',
'audit_v37_regulon_score_join.py','implement_v37_regulon_score_join_provenance_patch.py','implement_v37_manuscript_content_not_audit_diary.py','regulon_score_join_inputs/kappa_mu_locked_P0.csv','regulon_score_join_inputs/TRN.csv','regulon_score_join_inputs/v17_insight_substantiation_reference.json','V37_REGULON_SCORE_JOIN_INPUTS.md','V37_REGULON_SCORE_JOINED_GENES.csv','V37_REGULON_SCORE_JOIN_MEMBERSHIPS.csv','V37_REGULON_SCORE_JOIN_AUDIT.json','V37_REGULON_SCORE_JOIN_RUN.txt','V37_REGULON_SCORE_JOIN_INPUTS.md',
'legacy_suite_inputs/audit_v32_numbers.py','legacy_suite_inputs/v32_number_audit.json','legacy_suite_inputs/v32_number_audit.md','build_v37_372_check_port_inventory.py','V37_372_CHECK_PORT_INVENTORY.csv','V37_372_CHECK_PORT_INVENTORY.json','V37_372_CHECK_SUITE_PORT_PLAN.md','V37_REPRODUCIBILITY_FREEZE.md',
'verify_v37_incremental_audits.py','V37_INCREMENTAL_AUDIT_CHECK_LOG.txt','verify_v37_reproducibility_freeze.py','verify_v37_structure.py','V37_STRUCTURE_CHECK_LOG.txt','verify_v37_targeted_claims.py','V37_TARGETED_AUDIT_LOG.txt']
lines=[]
for rel in files:
 p=R/rel
 if not p.is_file():raise SystemExit('missing frozen file: '+rel)
 lines.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}')
(R/'V37_REPRODUCIBILITY_FREEZE.sha256').write_text('\n'.join(lines)+'\n')
print(f'Wrote bounded freeze manifest for {len(files)} files.')
