"""Recompute the baseline using only the standard library. Run from any directory."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
def read(rel):
    with (root / rel).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))
raw = read('data/public/mahindra_uv_sales_oct_2025_2026.csv')
derived = read('data/derived/mahindra_uv_family_comparison.csv')
controls = read('data/public/mahindra_uv_sales_control_totals.csv')
rows = {r['record_id']: r for r in raw}
checks = {}
checks['unique_source_row_ids'] = len(rows) == len(raw) == 16
checks['nonnegative_integer_sales'] = all(int(r[k]) >= 0 for r in raw for k in ['sales_oct_2025','sales_oct_2026'])
for y in ['2025','2026']:
    k = 'sales_oct_' + y
    checks['national_total_' + y] = sum(int(r[k]) for r in raw) == int(controls[0]['units_' + y])
membership = []
for g in derived:
    ids = g['source_record_ids'].split(';')
    membership += ids
    prior = sum(int(rows[i]['sales_oct_2025']) for i in ids)
    current = sum(int(rows[i]['sales_oct_2026']) for i in ids)
    checks[g['family'] + '_totals'] = prior == int(g['sales_oct_2025']) and current == int(g['sales_oct_2026'])
    checks[g['family'] + '_change'] = current - prior == int(g['change_units'])
    expected = round((current / prior - 1) * 100, 2) if prior else None
    checks[g['family'] + '_growth'] = (not g['yoy_pct']) if expected is None else abs(float(g['yoy_pct']) - expected) < 1e-9
    checks[g['family'] + '_share'] = abs(float(g['share_oct_2026_pct']) - round(current/73338*100,2)) < 1e-9
checks['families_partition_source_rows_once'] = len(membership) == len(raw) and set(membership) == set(rows)
checks['family_changes_reconcile_to_total'] = sum(int(g['change_units']) for g in derived) == 1714
reference = read('data/reference/supplied_five_model_inputs.csv')
ref_total = sum(int(r['units'])*int(r['stated_profit_per_vehicle_inr']) for r in reference)
checks['reference_arithmetic'] = ref_total == 35700000
checks['reference_row_totals'] = all(int(r['calculated_total_inr']) == int(r['units'])*int(r['stated_profit_per_vehicle_inr']) for r in reference)
checks['reference_units'] = sum(int(r['units']) for r in reference) == 190
for r in read('data/public/mahindra_automotive_financials_h1.csv'):
    prior, current = float(r['prior_value']), float(r['current_value'])
    change = round(current-prior,1) if r['unit']=='percent' else round((current/prior-1)*100,2)
    checks['financial_' + r['metric']] = abs(change-float(r['change'])) < 1e-9
result = dict(passed=all(checks.values()), check_count=len(checks), checks=checks,
              sales_2025=71624, sales_2026=73338, national_monthly_growth_pct=round((73338/71624-1)*100,2),
              reference_total_inr=ref_total, reference_display_discrepancy_inr=ref_total-35650000)
(root / 'validation').mkdir(exist_ok=True)
(root / 'validation/baseline_checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
if not result['passed']:
    raise SystemExit(1)
