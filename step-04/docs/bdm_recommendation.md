# BDM recommendation: improve follow-up coverage and reconcile booked deliveries

Prepared by Yash Bodhare. Market: Mumbai–Thane. Source cutoff: 28 November 2026, 00:00 IST.

## Recommendation and reasoning

Restore clear ownership and next actions for open opportunities. Resolve the five overdue booking records through a finance, inventory and delivery-status review. Once operating rules are validated, test additional owner reminders on prospective qualified opportunities.

This recommendation addresses visible record gaps without assuming that buying more leads, adding stock or lowering prices will solve them. The expected commercial effect remains a hypothesis. The operational records are constructed examples labelled `SYNTHETIC_OPERATIONS`.

## Evidence examined

The analysis joins 80 opportunities to their customer permissions, first attempts, designated next actions, current quotations and orders. Step 3's independently checked response calculations provide the historical staffed-minute values. Step 4 derives active-case flags, quote expiry, overdue booking status and a mutually exclusive primary action queue.

| Record finding | Sample evidence | What it supports | What remains unknown |
|---|---|---|---|
| Delivery commitment has elapsed | Five Booked orders are 33–38 calendar days past promise | A booked-order reconciliation is needed | Whether delivery really failed, status is stale, or another dependency exists |
| Initial response is absent | Four open enquiries exceed the proposed response target without an attempt | Inspect routing and make an initial response | Whether response timing changes the customer's eventual purchase |
| Next decision lacks coverage | Seven missing and 12 overdue next actions; 19 distinct opportunities | Reconfirm purchase timing, ownership and the next task | Whether task records reflect the actual customer conversation |
| Quotation terms have expired | Five open Quote sent opportunities | Review intent and obtain current matched terms | Whether price, timing, vehicle fit or another reason explains the delay |
| Response history is imperfect | 48 historical breaches, of which 31 are on open contactable records | A service-process investigation | A causal effect on conversion or staff performance |

## Avoid double-counting the work

The issue categories contain 33 flag occurrences but only **26 unique opportunities**. A case can have an expired quote and a missing task, or an overdue booking and uncovered follow-up.

The primary queue applies a deliberate operating order: overdue booking, missing initial response, missing/overdue next action, then any remaining expired quote. The resulting queue contains **5 + 4 + 16 + 1 = 26** cases. It is a workflow priority rule, not a calibrated profit score.

Every case retains all its flags so resolving one issue does not hide another. For example, giving OPP007 a next task resolves its missing-action flag while its expired quote remains visible.

## Worked decisions

### 1. OPP004: confirm two outstanding dependencies

OPP004 is Booked with finance documents pending and allocation pending. Its promised date is 21 October; the reporting cutoff is 28 November. The BDM asks finance and inventory to confirm the actual position, agrees the feasible next commitment with the accountable sales owner, and records what was communicated to the customer.

The record does not prove that purchasing another vehicle for stock will solve the case. The exact configuration, finance readiness and actual customer status need verification.

### 2. OPP005, OPP047 and OPP063: reconcile apparently ready bookings

These three records show finance Approved and stock Allocated while remaining Booked after the promised date. Check actual handover, invoice/order status, documentation, preparation and customer availability. Update stale records if handover has already occurred. If delivery is genuinely delayed, record the specific cause and responsible function.

Treating all five overdue bookings as a finance or inventory problem would overlook this distinction. Quoted customer amounts and booking deposits are not assumed lost profit.

### 3. OPP016, OPP036, OPP056 and OPP076: make the initial response

These four cases remain New without a first attempt despite exceeding the proposed staffed-time response target. Route each to an available owner, make the appropriate enquiry response and record the outcome. Inspect whether routing, availability, logging or handover caused the gap.

### 4. OPP007: resolve the next task and the expired terms

OPP007 has an expired quote and no designated next action. First reconfirm whether the customer is still in market, then obtain current comparable terms and agree the next decision date. A new task alone does not make an old quote current.

## Options considered

| Option | Proposed disposition | Evidence needed before a live decision |
|---|---|---|
| Restore next-action ownership and test reminder support | Selected pilot candidate | Valid process, owner capacity, eligible cohort, implemented tracking and approved incremental costs |
| Reconcile booked delivery commitments | Immediate operating review outside the experiment | Actual handover, order/invoice, finance, allocation and customer status |
| Review expired quotations | Normal sales process in both pilot groups | Current matched terms, customer timing and configuration fit |
| Increase paid acquisition | Defer the spending decision | Mature real source cohorts, campaign costs, attribution and delivered contribution |
| Increase vehicle allocation | Validate exact demand first | Requested variant, actual available/allocated stock, customer readiness and carrying cost |
| Apply broad discounts or price changes | Defer the pricing decision | Customer reasons, comparable quotes, funding and finance-approved contribution floors |

## Pilot hypothesis and economics

**Hypothesis:** additional owner reminders and manager exception review increase the probability that a qualified opportunity has a timely next decision, improving delivered contribution after incremental cost.

The test must distinguish true additional sales from earlier timing, customer mix, offer changes, delivery availability and normal service. Standard enquiry responses, legitimate quote refreshes and overdue booking reviews continue in both groups.

The planning workbook uses an explicitly illustrative 25% comparison delivery rate and 30% intervention rate over 20 opportunities per group. A one-delivery difference multiplied by a ₹57,500 sample contribution proxy, less ₹12,000 incremental fixed cost, yields ₹45,500 in the selected scenario. If rates are equal, the same pilot incurs a ₹12,000 cost with no assumed incremental delivery benefit.

These are editable planning assumptions, not projected or achieved Mahindra profit. The proxy is the mean contribution of 16 synthetic deliveries. Finance must validate marginal contribution, discount treatment, incentive reversals, variable costs and any additional carrying cost before commercial use. [Pilot design](pilot_brief.md).

## Handoff and decision status

BDM diagnosis, exception prioritization, the recommendation and pilot design are prepared. No customer contact, live CRM configuration, campaign, stock purchase or pilot has been executed.

The next work is stakeholder validation and BA process/requirements design, supported by dedicated analytics and marketing measurement. The [handoff matrix](role_handoff.md) defines the evidence and acceptance checks. Expansion depends on measured, sufficiently mature outcomes and complete economics rather than the planning example.
