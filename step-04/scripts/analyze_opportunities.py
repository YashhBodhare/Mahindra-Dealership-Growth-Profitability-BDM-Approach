"""Reproduce Step 4 diagnoses from the linked Step 3 source snapshot."""
from pathlib import Path
from datetime import datetime
from collections import Counter
import csv,json

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT.parent/'step-03/data/crm_sample.json'
d=json.loads(SOURCE.read_text())
cutoff=datetime.fromisoformat(d['config']['as_of_ist'])
dt=lambda v:datetime.fromisoformat(v) if v else None
contacts={x['customer_id']:x for x in d['contacts']}
acts={x['activity_id']:x for x in d['activities']}
quotes={x['quote_id']:x for x in d['quotes']}
orders={x['opportunity_id']:x for x in d['orders']}
response={x['opportunity_id']:x for x in d['expected_rows']}
sources={x['source_id']:x['source_name'] for x in d['sources']}
owners={x['owner_id']:x['owner_name'] for x in d['owners']}
rows=[]
for o in d['opportunities']:
    oid=o['opportunity_id'];c=contacts[o['customer_id']]
    a=acts.get(o['next_action_id']);q=quotes.get(o['current_quote_id']);order=orders.get(oid)
    first=[x for x in d['activities'] if x['opportunity_id']==oid and x['type']=='First attempt']
    open_flag=o['stage'] not in ['Delivered','Lost'] and c['enquiry_contact_permission']=='Allowed' and c['do_not_contact']=='No'
    unattempted=open_flag and not first and response[oid]['first_attempt_working_minutes']>d['config']['response_sla_minutes']
    missing=open_flag and (a is None or a['status']!='Open' or not a['scheduled_at_ist'])
    overdue=open_flag and a is not None and a['status']=='Open' and bool(a['scheduled_at_ist']) and dt(a['scheduled_at_ist'])<cutoff
    expired=open_flag and o['stage']=='Quote sent' and q is not None and dt(q['valid_until_ist'])<cutoff
    late_booking=open_flag and o['stage']=='Booked' and order is not None and order['status']=='Booked' and dt(order['promised_delivery_at_ist'])<cutoff
    primary='1. Booking review' if late_booking else '2. First response' if unattempted else '3. Follow-up' if missing or overdue else '4. Quote review' if expired else 'Routine'
    econ=None
    if order and order['status']=='Delivered':
        econ=order['net_vehicle_realization_inr']-order['dealer_acquisition_cost_inr']+order['recognized_incentives_inr']+order['ancillary_net_income_inr']-order['variable_selling_delivery_cost_inr']
    rows.append({'opportunity_id':oid,'customer_name':c['customer_name'],'sales_owner':owners[o['owner_id']],
      'stage':o['stage'],'buyer_profile':o['brief_id'],'source':sources[o['source_id']],
      'contact_allowed':'Yes' if c['enquiry_contact_permission']=='Allowed' and c['do_not_contact']=='No' else 'No',
      'first_attempt_at_ist':first[0]['completed_at_ist'] if first else None,
      'first_attempt_working_minutes':response[oid]['first_attempt_working_minutes'],
      'next_action_id':o['next_action_id'],'next_action_due_ist':a['scheduled_at_ist'] if a else None,
      'next_action_status':a['status'] if a else None,'quote_valid_until_ist':q['valid_until_ist'] if q else None,
      'order_status':order['status'] if order else None,'promised_delivery_at_ist':order['promised_delivery_at_ist'] if order else None,
      'finance_status':o['finance_status'],'stock_status':o['stock_status'],
      'open_contactable':int(open_flag),'unattempted_breached':int(unattempted),'missing_action':int(missing),
      'overdue_action':int(overdue),'expired_open_quote':int(expired),'overdue_booking':int(late_booking),
      'primary_queue':primary,'historical_sla_breach':int(response[oid]['response_sla']=='Breached'),
      'active_sla_breach':int(open_flag and response[oid]['response_sla']=='Breached'),
      'data_class':o['data_class'],'delivered_contribution_inr':econ})

flags=['unattempted_breached','missing_action','overdue_action','expired_open_quote','overdue_booking']
sets={f:{r['opportunity_id'] for r in rows if r[f]} for f in flags}
unique=set().union(*sets.values())
followup=sets['missing_action']|sets['overdue_action']
booking_records=[r for r in rows if r['overdue_booking']]
ready_bookings=[r for r in booking_records if r['finance_status']=='Approved' and r['stock_status']=='Allocated']
pending_bookings=[r for r in booking_records if r['finance_status']=='Documents pending' and r['stock_status']=='Allocation pending']
delivery_values=[r['delivered_contribution_inr'] for r in rows if r['delivered_contribution_inr'] is not None]
summary={**{f:len(ids) for f,ids in sets.items()},'followup_unique':len(followup),'priority_unique':len(unique),
 'historical_sla_breaches':sum(r['historical_sla_breach'] for r in rows),'active_sla_breaches':sum(r['active_sla_breach'] for r in rows),
 'bookings_recorded_ready':len(ready_bookings),'bookings_pending_both':len(pending_bookings),
 'primary_queue_counts':dict(Counter(r['primary_queue'] for r in rows)),
 'sample_delivered_contribution_total_inr':sum(delivery_values),'sample_delivered_count':len(delivery_values),
 'sample_average_delivered_contribution_inr':sum(delivery_values)/len(delivery_values),
 'booking_calendar_days_late_min':min((cutoff.date()-dt(r['promised_delivery_at_ist']).date()).days for r in booking_records),
 'booking_calendar_days_late_max':max((cutoff.date()-dt(r['promised_delivery_at_ist']).date()).days for r in booking_records)}
assert summary['priority_unique']==26
assert summary['followup_unique']==19
assert summary['bookings_recorded_ready']==3 and summary['bookings_pending_both']==2
assert sum(v for k,v in summary['primary_queue_counts'].items() if k!='Routine')==len(unique)
assert len({r['opportunity_id'] for r in rows})==len(rows)==80
assert sets['missing_action'].isdisjoint(sets['overdue_action'])
assert summary['sample_delivered_contribution_total_inr']==d['expected_metrics']['sample_contribution_30d']
with (ROOT/'data/case_evidence.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
result={'as_of_ist':d['config']['as_of_ist'],'data_class':'SYNTHETIC_OPERATIONS','source':'../step-03/data/crm_sample.json',
        'summary':summary,'case_sets':{k:sorted(v) for k,v in sets.items()},'rows':rows}
(ROOT/'data/diagnosis.json').write_text(json.dumps(result,indent=2))
(ROOT/'validation/diagnosis_checks.json').write_text(json.dumps({'status':'PASS','summary':summary,'record_count':len(rows)},indent=2))
print(json.dumps(summary,indent=2))
