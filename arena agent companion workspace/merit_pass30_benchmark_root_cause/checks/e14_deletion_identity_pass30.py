"""Check E14's upstream source and derived rows; not a new dynamics test."""
import csv
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'evidence'/'structural_pass27'
rows=list(csv.DictReader((base/'autopoiesis_ijO1366.csv').open())); bench=list(csv.DictReader((base/'novelty_structural_benchmark_e14.csv').open()));assert len(rows)==len(bench)==50
b={r['metabolite_id']:r for r in bench}
n=lambda r,k:float(r[k]);flag=lambda r:r['causally_internal']=='True'
assert all(flag(r)==bool(int(b[r['metabolite_id']]['dyn_internal'])) for r in rows)
print('baseline > threshold',sum(n(r,'baseline_prod_flux')>1e-6 for r in rows),'recovery > threshold',sum(n(r,'recovery_prod_flux')>1e-6 for r in rows))
print('both > threshold',sum(n(r,'baseline_prod_flux')>1e-6 and n(r,'recovery_prod_flux')>1e-6 for r in rows))
assert all(flag(r)==(n(r,'baseline_prod_flux')>1e-6 and n(r,'recovery_prod_flux')>1e-6) for r in rows)
print('all 50 flags equal conjunction of baseline and recovery threshold comparisons')
print('maximum abs recorded KO score',max(abs(n(r,'knockout_prod_flux')) for r in rows))
print('positive flags with positive KO biomass',sum(flag(r) and n(r,'knockout_biomass')>1e-6 for r in rows))
print('baseline/recovery threshold disagree for',[(r['metabolite_id'],n(r,'baseline_prod_flux'),n(r,'recovery_prod_flux')) for r in rows if (n(r,'baseline_prod_flux')>1e-6)!=(n(r,'recovery_prod_flux')>1e-6)])
print('The derivation follows from the script setting to zero every term in its knockout production score; it does not follow that all biochemical production is zero.')
