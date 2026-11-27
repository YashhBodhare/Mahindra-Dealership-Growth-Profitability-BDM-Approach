from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
d=json.loads((root/'data/step2_data.json').read_text())
checks={}
c=d['candidates']; b={r['brief_id']:r for r in d['briefs']}; s={r['source_id'] for r in d['sources']}
checks['candidate_ids_unique']=len({r['candidate_id'] for r in c})==len(c)==15
checks['three_scenario_briefs']=len(b)==3 and all(r['data_class']=='ANALYST_DEFINED_BUYER_SCENARIO' for r in b.values())
checks['candidate_sources_exist']=all(set(r['source_ids'].split(';'))<=s for r in c)
checks['candidate_briefs_exist']=all(r['brief_id'] in b for r in c)
checks['fuel_matches_brief']=all(r['fuel']==b[r['brief_id']]['fuel'] for r in c)
checks['eight_outlets']=len(d['dealers'])==8
checks['outlet_sources_exist']=all(r['source_id'] in s for r in d['dealers'])
checks['published_price_count']=sum(r['advertised_ex_showroom_inr'] is not None for r in c)==6
checks['no_missing_price_zero_fill']=all(r['advertised_ex_showroom_inr'] is None or r['advertised_ex_showroom_inr']>0 for r in c)
checks['no_sonet_dct_starting_price_assignment']=next(r for r in c if r['candidate_id']=='A07')['advertised_ex_showroom_inr'] is None
checks['delhi_price_basis_preserved']=all('Delhi' in r['price_basis'] for r in c if r['candidate_id'] in ['A05','C03'])
checks['all_profiles_covered']=all(any(r['brief_id']==i for r in c) for i in b)
o=d['ownership']; diff=o['petrol_inr_per_litre']/o['petrol_km_per_litre']-o['cng_inr_per_kg']/o['cng_km_per_kg']
net=o['annual_km']*diff-o['additional_annual_maintenance_inr']
payback=o['cng_purchase_premium_inr']/net
checks['illustrative_net_saving']=abs(net-73813.18681318681)<.001
checks['illustrative_payback']=abs(payback-1.08381718)<.0001
checks['zero_use_does_not_pay_back']=(0*diff-o['additional_annual_maintenance_inr'])<=0
result=dict(passed=all(checks.values()),checks=checks,illustrative_annual_saving_inr=net,illustrative_payback_years=payback)
(root/'validation/research_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
if not result['passed']: raise SystemExit(1)
