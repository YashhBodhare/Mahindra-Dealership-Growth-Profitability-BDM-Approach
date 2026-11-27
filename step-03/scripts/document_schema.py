"""Write the field dictionary for the canonical CRM entities."""
from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parents[1]
d=json.loads((ROOT/'data/crm_sample.json').read_text())
definitions={
 'customer_id':'Stable anonymous customer key. Foreign key from opportunities to contacts.',
 'customer_name':'Sample customer display label. No real customer name is used.',
 'email':'Unique demonstration contact key using the non-contactable example.invalid domain.',
 'locality':'Constructed customer catchment. Not a measured geographic demand distribution.',
 'preferred_channel':'Customer conversation channel recorded for the scenario.',
 'enquiry_contact_permission':'Allowed, Declined or Unknown for enquiry follow-up. Separate from marketing opt-in.',
 'do_not_contact':'Suppression flag. Yes prevents routine sales follow-up.',
 'marketing_opt_in':'Marketing subscription/permission is not established by this demonstration dataset.',
 'opportunity_id':'Stable key for one distinct vehicle purchase intent, not each activity or form submission.',
 'created_at_ist':'Original acquisition timestamp. Owns the cohort and must not be replaced by an import timestamp.',
 'source_id':'First recorded enquiry source, linked to sources.csv.',
 'campaign_id':'Constructed acquisition campaign key retained for later marketing analysis.',
 'owner_id':'Accountable sample sales owner. SO codes are not actual CRM user IDs.',
 'brief_id':'BF1/BF2/BF3 buyer scenario from Step 2, refined by customer-specific fields.',
 'candidate_id':'Exact selected Mahindra candidate ID from the Step 2 reference.',
 'competitor_candidate_id':'Exact competitor candidate ID for the same buyer profile. Does not assert complete equivalence.',
 'on_road_budget_inr':'Customer all-in budget. Not recognized revenue or deal profit.',
 'annual_km':'Expected customer annual driving distance used for qualification.',
 'purchase_horizon_days':'Days from acquisition to intended purchase. Used to distinguish nurture timing.',
 'must_haves':'Configuration, comfort, practicality or ownership requirements stated in the scenario.',
 'needed_by_ist':'Scenario customer need-by date. Separate from promised dealer delivery.',
 'stage':'Current opportunity stage; historical events remain on activities.',
 'stage_entered_at_ist':'Timestamp of entry into the current stage.',
 'finance_status':'Recorded finance dependency. An approval is not delivery.',
 'stock_status':'Recorded vehicle allocation dependency. A candidate listing does not establish local stock.',
 'blocker':'Current sales dependency; closed opportunities are labelled Closed.',
 'loss_reason':'Coded reason required for a Lost opportunity, including a cancelled booking.',
 'closed_at_ist':'Outcome timestamp for Delivered or Lost.',
 'current_quote_id':'Explicit foreign key to the selected current quote for this opportunity.',
 'next_action_id':'Explicit foreign key to one designated next open follow-up task. Other activities remain separate.',
 'activity_id':'Stable primary key for the activity/event/task.',
 'type':'First attempt, Contacted, Qualified, Test drive, Quote sent, Booked, Delivered, Lost, Nurture or Follow-up.',
 'event_at_ist':'When the event or task was recorded; a test-drive row uses the appointment-booking time.',
 'scheduled_at_ist':'Planned appointment or task due time. May be after the reporting cutoff.',
 'completed_at_ist':'Actual completion/engagement time. Blank for an uncompleted task or no-show appointment.',
 'outcome':'Observed scenario event result, including Attended, No show or two-way conversation.',
 'status':'Activity state or order state, according to the owning entity.',
 'action':'Specific task or completed commercial action attached to the opportunity.',
 'quote_id':'Stable sample quote key. Orders and current-quote references point to it.',
 'issued_at_ist':'When the sample itemized quote was issued.',
 'valid_until_ist':'End of sample quote validity. Its expiry does not automatically make the opportunity Lost.',
 'ex_showroom_inr':'Scenario customer quote component seeded from a Step 2 public candidate anchor. Not an actual dealer quote.',
 'registration_inr':'Assumed customer registration component. No current tax rate is asserted.',
 'insurance_inr':'Assumed customer insurance premium. Not dealer ancillary net income.',
 'accessories_inr':'Assumed optional customer accessories amount. Zero is confirmed none; blank is unknown.',
 'discount_inr':'Assumed unconditional customer quote discount; subtracted once from the quoted total.',
 'written_total_inr':'Independent sample written quote total used to reconcile calculated cash payable.',
 'evidence_reference':'DEMO-QUOTE identifier, not evidence of a real quotation or dealer interaction.',
 'terms_confirmed':'Scenario confirmation of the quote terms. Live evidence remains to be collected.',
 'order_id':'Stable booking/order key linked to its opportunity and quote.',
 'booked_at_ist':'Customer booking timestamp. Does not establish delivered revenue or profit.',
 'promised_delivery_at_ist':'Scenario dealer commitment, distinct from the customer need-by date.',
 'cancelled_at_ist':'Cancellation timestamp for a Cancelled order.',
 'delivered_at_ist':'Actual scenario delivery timestamp; required before contribution can be recognized here.',
 'net_vehicle_realization_inr':'Assumed finance realization net of recoverable tax and already net of vehicle discounts.',
 'dealer_acquisition_cost_inr':'Assumed dealer acquisition cost on the same net tax basis as realization.',
 'recognized_incentives_inr':'Assumed recognized incentive income after any relevant reversals.',
 'ancillary_net_income_inr':'Assumed ancillary net income. Not gross insurance premium or financing principal.',
 'variable_selling_delivery_cost_inr':'Assumed attributable variable transaction costs. Fixed overhead and campaign costs are excluded.',
 'economics_basis':'Explicit finance basis and assumption status for all sample orders.',
 'data_class':'SYNTHETIC_OPERATIONS for every operational row.'}
conditional={'loss_reason':'Lost stage','closed_at_ist':'Lost or Delivered stage','current_quote_id':'Quote sent or later selling stage',
 'next_action_id':'Contactable open opportunity','scheduled_at_ist':'Appointment or designated next task','completed_at_ist':'Completed event or attended appointment',
 'cancelled_at_ist':'Cancelled order','delivered_at_ist':'Delivered order'}
finance=['net_vehicle_realization_inr','dealer_acquisition_cost_inr','recognized_incentives_inr','ancillary_net_income_inr','variable_selling_delivery_cost_inr']
rows=[]
for entity in ['contacts','opportunities','activities','quotes','orders']:
 for key in d[entity][0]:
  present=[r[key] for r in d[entity] if r[key] is not None and r[key]!='']
  dtype='datetime (IST)' if key.endswith('_ist') else 'number' if present and isinstance(present[0],(int,float)) else 'text'
  unit='INR' if key.endswith('_inr') else 'km/year' if key=='annual_km' else 'days' if key=='purchase_horizon_days' else ''
  required='Delivered order' if key in finance else conditional.get(key,'At record creation')
  rows.append({'entity':entity,'field':key,'type':dtype,'unit':unit,'required_when':required,'definition':definitions[key]})
with (ROOT/'docs/data_dictionary.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(f'Documented {len(rows)} canonical fields')
