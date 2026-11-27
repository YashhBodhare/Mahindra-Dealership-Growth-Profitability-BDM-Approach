import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

// Deterministic operational examples. No actual dealership records are generated.
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const ref=JSON.parse(await fs.readFile(path.join(root,'data/step2_reference.json'),'utf8'));
const DAY=86400000,MIN=60000;
// All naive ISO timestamps in CSV/Excel are local IST wall time, not UTC.
// Internally UTC arithmetic is used only to represent those wall-clock components.
const config={as_of_ist:'2026-11-28T00:00:00',observation_days:30,response_sla_minutes:30,
 business_open_hour:10,business_close_hour:19,weekend_mask:'0000001',stale_stage_days:7,
 data_class:'SYNTHETIC_OPERATIONS',project_owner:'Yash Bodhare'};
const asDate=s=>new Date(s.endsWith('Z')?s:s+'Z');
const iso=d=>d.toISOString().slice(0,19);
const addDays=(s,n)=>iso(new Date(asDate(s).getTime()+n*DAY));
const addMins=(s,n)=>iso(new Date(asDate(s).getTime()+n*MIN));
const isOpenDay=d=>d.getUTCDay()!==0;
export function workingMinutes(start,end){
 let s=asDate(start),e=asDate(end),minutes=0;
 if(e<=s)return 0;
 for(let d=new Date(Date.UTC(s.getUTCFullYear(),s.getUTCMonth(),s.getUTCDate()));d<=e;d=new Date(+d+DAY)){
  if(!isOpenDay(d))continue;
  const o=new Date(+d+10*60*MIN),c=new Date(+d+19*60*MIN);
  minutes+=Math.max(0,Math.min(+e,+c)-Math.max(+s,+o))/MIN;
 }
 return minutes;
}
export function addWorkingMinutes(start,minutes){
 let t=asDate(start);
 while(true){
  const d=new Date(Date.UTC(t.getUTCFullYear(),t.getUTCMonth(),t.getUTCDate()));
  const o=new Date(+d+10*60*MIN),c=new Date(+d+19*60*MIN);
  if(!isOpenDay(d)||t>=c){t=new Date(+d+DAY+10*60*MIN);continue;}
  if(t<o)t=o;
  const available=(c-t)/MIN;
  if(minutes<=available)return iso(new Date(+t+minutes*MIN));
  minutes-=available;t=new Date(+d+DAY+10*60*MIN);
 }
}
const sources=[
 {source_id:'SRC01',source_name:'Search enquiry',campaign_id:'DEMO_SEARCH',attribution:'First recorded enquiry source'},
 {source_id:'SRC02',source_name:'Showroom walk-in',campaign_id:'DEMO_WALKIN',attribution:'First recorded enquiry source'},
 {source_id:'SRC03',source_name:'Customer referral',campaign_id:'DEMO_REFERRAL',attribution:'First recorded enquiry source'},
 {source_id:'SRC04',source_name:'Community event',campaign_id:'DEMO_EVENT',attribution:'First recorded enquiry source'}];
const owners=[{owner_id:'SO1',owner_name:'Sales owner 1'},{owner_id:'SO2',owner_name:'Sales owner 2'},{owner_id:'SO3',owner_name:'Sales owner 3'}];
const stages=[
 ['New','Open','Unique enquiry, source, contact link and owner exist.','Assign owner and make the first attempt.'],
 ['Contacted','Open','A two-way substantive conversation is logged.','Capture budget, usage, timing and purchase needs.'],
 ['Qualified','Open','Budget, annual usage, purchase horizon and needs are captured.','Confirm configuration and arrange a suitable test drive.'],
 ['Test drive booked','Open','Appointment, date and responsible owner are recorded.','Confirm attendance and vehicle availability.'],
 ['Test drive completed','Open','Attendance and driving feedback are recorded.','Resolve fit concerns and issue a dated quotation.'],
 ['Quote sent','Open','Itemized dated quote and validity are recorded.','Review budget, competitor terms and next decision.'],
 ['Booked','Open','Booking/order record and a promised date exist.','Confirm finance and vehicle allocation before promising delivery.'],
 ['Delivered','Won','Delivery and complete sample finance inputs are recorded.','Reconcile contribution and close the opportunity.'],
 ['Lost','Lost','Loss date, coded reason and supporting explanation are recorded.','Close routine follow-up and retain the reason.'],
 ['Nurture','Open','Later purchase timing and permitted next contact are recorded.','Agree a follow-up date suited to the purchase horizon.']
].map((s,i)=>({stage_order:i+1,stage:s[0],category:s[1],entry_gate:s[2],bdm_action:s[3]}));
const historical=[
 ['Delivered','Delivered','Delivered','Booked','Booked','Quote sent','Quote sent','Test drive completed','Qualified','Qualified','Contacted','Lost','Lost','Lost','Nurture'],
 ['Delivered','Delivered','Delivered','Delivered','Delivered','Booked','Quote sent','Test drive completed','Qualified','Lost','Lost','Lost','Lost','Lost','Nurture'],
 ['Delivered','Delivered','Delivered','Delivered','Delivered','Delivered','Booked','Quote sent','Test drive completed','Qualified','Lost','Lost','Lost','Lost','Nurture'],
 ['Delivered','Delivered','Booked','Quote sent','Test drive completed','Test drive completed','Qualified','Qualified','Contacted','Lost','Lost','Lost','Lost','Nurture','Nurture']];
const recent=['New','Contacted','Qualified','Test drive booked','Quote sent'];
const level={'New':0,'Contacted':1,'Qualified':2,'Test drive booked':3,'Test drive completed':4,'Quote sent':5,'Booked':6,'Delivered':7};
const contacts=[],opportunities=[],activities=[],quotes=[],orders=[];
const lossReasons=['Competitor offer','Delivery timing','Finance declined','Unreachable','Budget mismatch','Booking cancelled'];
let actSeq=0;
function activity(o,type,at,{scheduled=null,completed=at,outcome='Completed',status='Completed',action=''}={}){
 const a={activity_id:`ACT${String(++actSeq).padStart(4,'0')}`,opportunity_id:o.opportunity_id,type,event_at_ist:at,
  scheduled_at_ist:scheduled,completed_at_ist:completed,outcome,status,owner_id:o.owner_id,action,data_class:config.data_class};
 activities.push(a);return a;
}
const eventTime=(o,days)=>addWorkingMinutes(addDays(o.created_at_ist,days),0);
for(let si=0;si<4;si++)for(let j=0;j<20;j++){
 const old=j<15,idx=si*20+j+1,id=String(idx).padStart(3,'0');
 const stage=old?historical[si][j]:recent[j-15];
 const brief=ref.briefs[(j+si)%3],bf=brief.brief_id;
 const created=old?`2026-10-${String(1+j).padStart(2,'0')}T${String(10+si).padStart(2,'0')}:00:00`:
  ['2026-11-27','2026-11-26','2026-11-24','2026-11-22','2026-11-18'][j-15]+`T${String(10+si).padStart(2,'0')}:00:00`;
 const selected=bf==='BF1'?(j%2?'A02':'A01'):bf==='BF2'?'M01':'C01';
 const rival=bf==='BF1'?['A03','A05','A06','A07'][j%4]:bf==='BF2'?['M02','M03','M04','M05'][j%4]:['C02','C03'][j%2];
 const reason=stage==='Lost'?lossReasons[(j+si)%6]:'';
 let lev=level[stage]??(stage==='Nurture'?2:reason==='Unreachable'||reason==='Budget mismatch'?1:reason==='Booking cancelled'?6:5);
 const contact={customer_id:`CUS${id}`,customer_name:`Sample customer ${id}`,email:`customer${id}@example.invalid`,
  locality:['Thane West','Mulund','Ghodbunder Road','Mumbai suburbs'][j%4],preferred_channel:['Phone','Email','WhatsApp'][j%3],
  enquiry_contact_permission:reason==='Unreachable'?'Unknown':'Allowed',do_not_contact:reason==='Budget mismatch'?'Yes':'No',
  marketing_opt_in:'Not recorded',data_class:config.data_class};
 if(reason==='Budget mismatch')contact.enquiry_contact_permission='Declined';
 contacts.push(contact);
 const o={opportunity_id:`OPP${id}`,customer_id:contact.customer_id,created_at_ist:created,source_id:sources[si].source_id,
  campaign_id:sources[si].campaign_id,owner_id:owners[(j+si)%3].owner_id,brief_id:bf,candidate_id:selected,competitor_candidate_id:rival,
  on_road_budget_inr:brief.on_road_cap_inr-(reason==='Budget mismatch'?250000:0),annual_km:brief.annual_km,
  purchase_horizon_days:stage==='Nurture'?90:30,must_haves:brief.must_haves,needed_by_ist:addDays(created,stage==='Nurture'?90:30),
  stage,stage_entered_at_ist:created,finance_status:stage==='Delivered'?'Complete':stage==='Booked'?(j%2?'Documents pending':'Approved'):'Not assessed',
  stock_status:stage==='Delivered'?'Delivered':stage==='Booked'?(j%2?'Allocation pending':'Allocated'):'To confirm',
  blocker:['Delivered','Lost'].includes(stage)?'Closed':stage==='Booked'?(j%2?'Stock and finance':'Delivery confirmation'):stage==='Nurture'?'Later purchase timing':
    stage==='Quote sent'?'Matched competitor quotation':bf==='BF3'?'CNG usage and luggage fit':bf==='BF1'?'Gearbox and camera fit':'Budget and variant fit',
  loss_reason:reason,closed_at_ist:null,current_quote_id:null,next_action_id:null,data_class:config.data_class};
 opportunities.push(o);
 if(stage!=='New'){
  const mins=[15,10,20,50][si]+(j%3)*15;
  const attempt=addWorkingMinutes(created,mins);
  activity(o,'First attempt',attempt,{outcome:reason==='Unreachable'?'No response':'Attempt logged',action:'Respond to the enquiry'});
  if(reason!=='Unreachable')activity(o,'Contacted',addWorkingMinutes(attempt,20),{outcome:'Two-way conversation',action:'Discuss purchase need'});
  if(lev>=2){activity(o,'Qualified',eventTime(o,2),{action:'Record budget, usage, timing and needs'});o.stage_entered_at_ist=eventTime(o,2);}
  if(lev>=3){
   const scheduled=eventTime(o,4),attended=lev>=4;
   activity(o,'Test drive',eventTime(o,3),{scheduled,completed:attended?scheduled:null,
    outcome:attended?'Attended':asDate(scheduled)<asDate(config.as_of_ist)?'No show':'Scheduled',
    status:attended?'Completed':asDate(scheduled)<asDate(config.as_of_ist)?'No show':'Scheduled',action:'Test the exact shortlisted configuration'});
   o.stage_entered_at_ist=eventTime(o,attended?4:3);
  }
  if(lev>=5){
   const cand=ref.candidates.find(x=>x.candidate_id===selected),qAt=eventTime(o,5);
   const ex=cand.advertised_ex_showroom_inr;
   const q={quote_id:`QUO${id}`,opportunity_id:o.opportunity_id,candidate_id:selected,issued_at_ist:qAt,valid_until_ist:addDays(qAt,7),
    ex_showroom_inr:ex,registration_inr:65000+(j%3)*5000,insurance_inr:32000+(j%3)*3000,
    accessories_inr:j%2?7000:0,discount_inr:j%3===0?10000:0,written_total_inr:0,
    evidence_reference:`DEMO-QUOTE-${id}`,terms_confirmed:'Yes',data_class:config.data_class};
   q.written_total_inr=ex+q.registration_inr+q.insurance_inr+q.accessories_inr-q.discount_inr;
   quotes.push(q);o.current_quote_id=q.quote_id;activity(o,'Quote sent',qAt,{action:'Review the itemized sample quote'});o.stage_entered_at_ist=qAt;
  }
  if(lev>=6){
   const booked=eventTime(o,9),delivered=stage==='Delivered'?eventTime(o,18):null;
   const net=bf==='BF1'?900000:bf==='BF2'?820000:870000;
   const order={order_id:`ORD${id}`,opportunity_id:o.opportunity_id,quote_id:`QUO${id}`,booked_at_ist:booked,
    promised_delivery_at_ist:eventTime(o,17+j%3),status:delivered?'Delivered':reason==='Booking cancelled'?'Cancelled':'Booked',
    cancelled_at_ist:reason==='Booking cancelled'?eventTime(o,14):null,delivered_at_ist:delivered,
    net_vehicle_realization_inr:delivered?net:null,dealer_acquisition_cost_inr:delivered?net-45000-(j%3)*4000:null,
    recognized_incentives_inr:delivered?6000:null,ancillary_net_income_inr:delivered?8000:null,
    variable_selling_delivery_cost_inr:delivered?5000:null,economics_basis:'Assumed net of recoverable tax; finance unverified',data_class:config.data_class};
   orders.push(order);activity(o,'Booked',booked,{action:'Record the booking and promised delivery date'});o.stage_entered_at_ist=booked;
   if(delivered){activity(o,'Delivered',delivered,{action:'Reconcile transaction contribution'});o.closed_at_ist=delivered;o.stage_entered_at_ist=delivered;}
  }
  if(stage==='Lost'){
   const lostAt=eventTime(o,reason==='Booking cancelled'?14:reason==='Unreachable'||reason==='Budget mismatch'?7:12);
   o.closed_at_ist=lostAt;o.stage_entered_at_ist=lostAt;
   activity(o,'Lost',lostAt,{outcome:reason,action:'Record the stated reason and close routine follow-up'});
  }
  if(stage==='Nurture'){o.stage_entered_at_ist=eventTime(o,3);activity(o,'Nurture',o.stage_entered_at_ist,{action:'Agree timing for later purchase'});}
  if(stage==='Contacted')o.stage_entered_at_ist=addWorkingMinutes(addWorkingMinutes(created,[15,10,20,50][si]+(j%3)*15),20);
 }
 if(!['Delivered','Lost'].includes(stage)&&idx%7!==0){
  const due=addWorkingMinutes(stage==='Nurture'?'2026-12-15T11:00:00':`2026-11-${[26,28,29][idx%3]}T11:00:00`,0);
  const action=stage==='Booked'?'Confirm finance documents, allocation and delivery date':stage==='New'?'Make the first enquiry response':
   stage==='Nurture'?'Reconfirm the agreed purchase timing':stage==='Quote sent'?'Obtain a matched competitor quote and review current terms':
   bf==='BF3'?'Review refuelling access, luggage and expected usage':'Agree the next test drive or purchase discussion';
  const next=activity(o,'Follow-up',created,{scheduled:due,completed:null,outcome:'Pending',status:'Open',action});o.next_action_id=next.activity_id;
 }
}

// Independent source metrics used to verify Excel formulas.
const asof=asDate(config.as_of_ist),rows=[];
for(const o of opportunities){
 const c=contacts.find(c=>c.customer_id===o.customer_id),a=activities.filter(a=>a.opportunity_id===o.opportunity_id);
 const windowEnd=new Date(+asDate(o.created_at_ist)+config.observation_days*DAY),mature=asof>=windowEnd;
 const event=type=>a.find(x=>x.type===type),within=(type,key='completed_at_ist')=>{const x=event(type);return !!x?.[key]&&asDate(x[key])<=windowEnd&&asDate(x[key])<=asof;};
 const first=event('First attempt'),mins=workingMinutes(o.created_at_ist,first?.completed_at_ist??config.as_of_ist);
 const next=a.filter(x=>x.status==='Open').sort((x,y)=>String(x.scheduled_at_ist).localeCompare(String(y.scheduled_at_ist)))[0];
 const allowed=c.enquiry_contact_permission==='Allowed'&&c.do_not_contact==='No';
 const closed=['Lost','Delivered'].includes(o.stage),actStatus=closed?'Closed':!allowed?'Restricted':!next?'Missing action':asDate(next.scheduled_at_ist)<asof?'Overdue':'Scheduled';
 const order=orders.find(x=>x.opportunity_id===o.opportunity_id&&x.status==='Delivered');
 const contribution=order?order.net_vehicle_realization_inr-order.dealer_acquisition_cost_inr+order.recognized_incentives_inr+order.ancillary_net_income_inr-order.variable_selling_delivery_cost_inr:0;
 rows.push({opportunity_id:o.opportunity_id,source_id:o.source_id,mature,age_days:Math.floor((asof-asDate(o.created_at_ist))/DAY),
  first_attempt_working_minutes:mins,response_sla:first?'Met':mins<=config.response_sla_minutes?'Pending':'Breached',
  sla_met:!!first&&mins<=config.response_sla_minutes,action_status:actStatus,
  qualified_within_window:within('Qualified'),test_drive_booked_within_window:within('Test drive','event_at_ist'),
  test_drive_attended_within_window:within('Test drive'),quote_within_window:within('Quote sent'),
  booked_within_window:within('Booked'),delivered_within_window:within('Delivered'),
  delivered_contribution_within_window:within('Delivered')?contribution:0});
 rows.at(-1).response_sla=first?(mins<=config.response_sla_minutes?'Met':'Breached'):rows.at(-1).response_sla;
}
const matured=rows.filter(x=>x.mature);
const metrics={unique_enquiries:rows.length,mature_enquiries:matured.length,recent_enquiries:rows.length-matured.length,
 delivered_30d:matured.filter(x=>x.delivered_within_window).length,
 delivered_conversion_30d:matured.filter(x=>x.delivered_within_window).length/matured.length,
 qualified_30d:matured.filter(x=>x.qualified_within_window).length,
 booked_30d:matured.filter(x=>x.booked_within_window).length,
 sample_contribution_30d:matured.reduce((s,x)=>s+x.delivered_contribution_within_window,0),
 overdue_actions:rows.filter(x=>x.action_status==='Overdue').length,missing_actions:rows.filter(x=>x.action_status==='Missing action').length,
 response_sla_breached:rows.filter(x=>x.response_sla==='Breached').length,
 open_bookings:orders.filter(x=>x.status==='Booked').length,
 cancelled_bookings:orders.filter(x=>x.status==='Cancelled').length};
const dataset={config,sources,owners,stages,contacts,opportunities,activities,quotes,orders,reference:ref,expected_rows:rows,expected_metrics:metrics};
await fs.writeFile(path.join(root,'data/crm_sample.json'),JSON.stringify(dataset,null,2));
function csvValue(x){if(x===null||x===undefined)return '';const s=String(x);return /[",\n\r]/.test(s)?'"'+s.replaceAll('"','""')+'"':s;}
export async function csv(file,records,keys=Object.keys(records[0]??{})){
 await fs.writeFile(path.join(root,file),[keys.map(csvValue).join(','),...records.map(r=>keys.map(k=>csvValue(r[k])).join(','))].join('\n')+'\n');
}
for(const [name,data]of Object.entries({contacts,opportunities,activities,quotes,orders,sources,owners,stages}))await csv(`data/${name}.csv`,data);
const imports=opportunities.map(o=>{const c=contacts.find(c=>c.customer_id===o.customer_id);return {
 'Email':c.email,'First name':'Sample','Last name':c.customer_name.replace('Sample ',''),
 'Deal name':`${o.opportunity_id} XUV 3XO ${o.brief_id}`,'Pipeline':'Mumbai Thane Retail','Deal stage':o.stage,
 'Project customer ID':c.customer_id,'Project opportunity ID':o.opportunity_id,'Data class':config.data_class,
 'Customer locality':c.locality,'Customer brief':o.brief_id,'Candidate ID':o.candidate_id,'Competitor candidate ID':o.competitor_candidate_id,
 'On-road budget INR':o.on_road_budget_inr,'Annual usage km':o.annual_km,'Purchase horizon days':o.purchase_horizon_days,
 'Project lead source':sources.find(s=>s.source_id===o.source_id).source_name,
 'Project owner code':o.owner_id,'Enquiry contact permission':c.enquiry_contact_permission,'Do not contact flag':c.do_not_contact};});
await csv('data/hubspot_contact_deal_demo.csv',imports);
await csv('data/hubspot_trial_five_demo.csv',[3,6,15,16,17].map(i=>imports[i]));
await fs.writeFile(path.join(root,'validation/source_metrics.json'),JSON.stringify(metrics,null,2));
console.log(JSON.stringify({counts:Object.fromEntries(Object.entries({contacts,opportunities,activities,quotes,orders}).map(([k,v])=>[k,v.length])),metrics}));
