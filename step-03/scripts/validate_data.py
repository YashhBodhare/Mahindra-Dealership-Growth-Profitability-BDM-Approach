"""Validate the supplied CRM sample using only Python's standard library."""
from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter
import json

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / 'data/crm_sample.json').read_text())
ASOF = datetime.fromisoformat(D['config']['as_of_ist'])
WINDOW = timedelta(days=D['config']['observation_days'])
CHECKS = []

def check(name, condition):
    CHECKS.append({'check': name, 'pass': bool(condition)})
    if not condition:
        raise AssertionError(name)

def dt(value):
    return datetime.fromisoformat(value) if value else None

def working_minutes(start, end):
    start, end = dt(start), dt(end)
    day = start.replace(hour=0, minute=0, second=0)
    result = 0.0
    while day <= end:
        if day.weekday() != 6:
            begin = max(start, day.replace(hour=10))
            finish = min(end, day.replace(hour=19))
            result += max(0, (finish - begin).total_seconds() / 60)
        day += timedelta(days=1)
    return result

def index(entity, key):
    rows = D[entity]
    check(f'{entity}: unique {key}', len({r[key] for r in rows}) == len(rows))
    return {r[key]: r for r in rows}

contacts = index('contacts', 'customer_id')
opps = index('opportunities', 'opportunity_id')
acts = index('activities', 'activity_id')
quotes = index('quotes', 'quote_id')
orders = index('orders', 'order_id')
candidates = {r['candidate_id']: r for r in D['reference']['candidates']}
sources = {r['source_id'] for r in D['sources']}
owners = {r['owner_id'] for r in D['owners']}
stage_names = {r['stage'] for r in D['stages']}
check('unique sample email', len({r['email'] for r in contacts.values()}) == len(contacts))
check('non-contactable sample email domain', all(r['email'].endswith('@example.invalid') for r in contacts.values()))
check('source records are labelled synthetic', all(r['data_class'] == 'SYNTHETIC_OPERATIONS' for entity in ['contacts','opportunities','activities','quotes','orders'] for r in D[entity]))

for oid, o in opps.items():
    check(f'{oid}: customer, source and owner keys', o['customer_id'] in contacts and o['source_id'] in sources and o['owner_id'] in owners)
    check(f'{oid}: stage enumeration', o['stage'] in stage_names)
    check(f'{oid}: exact own and competitor profile match', all(k in candidates and candidates[k]['brief_id'] == o['brief_id'] for k in [o['candidate_id'], o['competitor_candidate_id']]))
    check(f'{oid}: chronological stage snapshot', dt(o['created_at_ist']) <= dt(o['stage_entered_at_ist']) <= ASOF)
    if o['current_quote_id']:
        check(f'{oid}: current quote association', o['current_quote_id'] in quotes and quotes[o['current_quote_id']]['opportunity_id'] == oid)
    if o['next_action_id']:
        a = acts[o['next_action_id']]
        check(f'{oid}: designated next task association', a['opportunity_id'] == oid and a['status'] == 'Open' and bool(a['scheduled_at_ist']))
    if o['stage'] in ['Delivered','Lost']:
        check(f'{oid}: closed opportunity has no open sales task', not o['next_action_id'] and bool(o['closed_at_ist']))
    if o['stage'] == 'Lost':
        check(f'{oid}: coded loss reason exists', bool(o['loss_reason']))

for aid, a in acts.items():
    check(f'{aid}: opportunity and owner keys', a['opportunity_id'] in opps and a['owner_id'] in owners)
    o = opps[a['opportunity_id']]
    check(f'{aid}: event lies within source snapshot', dt(o['created_at_ist']) <= dt(a['event_at_ist']) <= ASOF)
    if a['completed_at_ist']:
        check(f'{aid}: completion chronology', dt(a['event_at_ist']) <= dt(a['completed_at_ist']) <= ASOF)
    if a['type'] == 'Test drive':
        check(f'{aid}: appointment booking chronology', dt(a['event_at_ist']) <= dt(a['scheduled_at_ist']))
        check(f'{aid}: attendance agrees with completion', (a['outcome'] == 'Attended') == bool(a['completed_at_ist']))

for qid, q in quotes.items():
    check(f'{qid}: opportunity and candidate keys', q['opportunity_id'] in opps and q['candidate_id'] in candidates)
    check(f'{qid}: dated quote validity', dt(q['issued_at_ist']) <= dt(q['valid_until_ist']) and dt(q['issued_at_ist']) <= ASOF)
    total = q['ex_showroom_inr'] + q['registration_inr'] + q['insurance_inr'] + q['accessories_inr'] - q['discount_inr']
    check(f'{qid}: quote reconciliation', total == q['written_total_inr'])
    check(f'{qid}: sample evidence is explicit', q['evidence_reference'].startswith('DEMO-QUOTE-'))

finance_fields = ['net_vehicle_realization_inr','dealer_acquisition_cost_inr','recognized_incentives_inr','ancillary_net_income_inr','variable_selling_delivery_cost_inr']
for order_id, o in orders.items():
    check(f'{order_id}: quote and opportunity association', o['opportunity_id'] in opps and o['quote_id'] in quotes and quotes[o['quote_id']]['opportunity_id'] == o['opportunity_id'])
    check(f'{order_id}: booked after quote', dt(o['booked_at_ist']) >= dt(quotes[o['quote_id']]['issued_at_ist']))
    check(f'{order_id}: delivery and cancellation are exclusive', not(o['delivered_at_ist'] and o['cancelled_at_ist']))
    if o['status'] == 'Delivered':
        check(f'{order_id}: delivered chronology', dt(o['booked_at_ist']) <= dt(o['delivered_at_ist']) <= ASOF)
        check(f'{order_id}: complete delivered finance inputs', all(isinstance(o[k], (int,float)) for k in finance_fields))
    else:
        check(f'{order_id}: no premature contribution inputs', all(o[k] is None for k in finance_fields))
    if o['status'] == 'Cancelled':
        check(f'{order_id}: cancellation chronology', dt(o['booked_at_ist']) <= dt(o['cancelled_at_ist']) <= ASOF)

rows=[]
for oid, o in opps.items():
    linked=[a for a in acts.values() if a['opportunity_id'] == oid]
    events={a['type']: a for a in linked}
    created=dt(o['created_at_ist']); end=min(ASOF,created+WINDOW)
    within=lambda typ,field='completed_at_ist': typ in events and bool(events[typ][field]) and created <= dt(events[typ][field]) <= end
    first=events.get('First attempt')
    minutes=working_minutes(o['created_at_ist'],first['completed_at_ist'] if first else D['config']['as_of_ist'])
    closed=o['stage'] in ['Delivered','Lost']; c=contacts[o['customer_id']]
    allowed=c['enquiry_contact_permission']=='Allowed' and c['do_not_contact']=='No'
    next_action=acts.get(o['next_action_id'])
    state='Closed' if closed else 'Restricted' if not allowed else 'Missing action' if next_action is None else 'Overdue' if dt(next_action['scheduled_at_ist']) < ASOF else 'Scheduled'
    delivered=[x for x in orders.values() if x['opportunity_id']==oid and x['status']=='Delivered']
    contribution=sum(x['net_vehicle_realization_inr']-x['dealer_acquisition_cost_inr']+x['recognized_incentives_inr']+x['ancillary_net_income_inr']-x['variable_selling_delivery_cost_inr'] for x in delivered)
    rows.append({'id':oid,'mature':ASOF>=created+WINDOW,'delivered':within('Delivered'),'booked':within('Booked'),
                 'qualified':within('Qualified'),'contribution':contribution if within('Delivered') else 0,
                 'state':state,'breach':minutes>D['config']['response_sla_minutes'],'minutes':minutes})

mature=[r for r in rows if r['mature']]
actual={'unique_enquiries':len(rows),'mature_enquiries':len(mature),'recent_enquiries':len(rows)-len(mature),
        'delivered_30d':sum(r['delivered'] for r in mature),'delivered_conversion_30d':sum(r['delivered'] for r in mature)/len(mature),
        'qualified_30d':sum(r['qualified'] for r in mature),'booked_30d':sum(r['booked'] for r in mature),
        'sample_contribution_30d':sum(r['contribution'] for r in mature),
        'overdue_actions':sum(r['state']=='Overdue' for r in rows),'missing_actions':sum(r['state']=='Missing action' for r in rows),
        'response_sla_breached':sum(r['breach'] for r in rows),
        'open_bookings':sum(o['status']=='Booked' for o in orders.values()),'cancelled_bookings':sum(o['status']=='Cancelled' for o in orders.values())}
for key, expected in D['expected_metrics'].items():
    check(f'independent metric: {key}', abs(actual[key]-expected)<1e-8)

# Calendar boundary cases, independent of the generated record patterns.
check('Sunday to Monday response clock', working_minutes('2026-11-22T11:00:00','2026-11-23T10:30:00')==30)
check('closed overnight response clock', working_minutes('2026-11-23T19:30:00','2026-11-24T10:20:00')==20)
check('Saturday remains staffed', working_minutes('2026-11-21T10:00:00','2026-11-21T10:45:00')==45)
check('bookings reconcile at cutoff', actual['booked_30d']==actual['delivered_30d']+actual['open_bookings']+actual['cancelled_bookings'])

result={'status':'PASS','checks_passed':len(CHECKS),'metrics':actual,
        'operating_exceptions':{'missing_action_ids':[r['id'] for r in rows if r['state']=='Missing action'],
                                'overdue_action_ids':[r['id'] for r in rows if r['state']=='Overdue']},
        'checks':CHECKS}
(ROOT/'validation/data_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({'status':result['status'],'checks_passed':len(CHECKS),'metrics':actual},indent=2))
