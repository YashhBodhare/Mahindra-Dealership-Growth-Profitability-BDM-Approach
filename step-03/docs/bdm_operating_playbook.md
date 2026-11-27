# BDM Step 3 — CRM operations and sales baseline

Prepared by Yash Bodhare. Mumbai–Thane. Reporting snapshot: 28 November 2026, 00:00 IST.

## 1. Commercial decision

**Where should the sales team act next to progress suitable customers towards delivery while protecting transaction contribution?**

The first pipeline covers XUV 3XO opportunities. It carries the Step 2 buyer profile, shortlisted Mahindra configuration and exact competitor candidate into the sales record. Wider Bolero and Scorpio investigations remain separate workstreams.

The BDM owns the commercial rules, sales prioritization and escalation. Sales owners maintain conversations and next actions. Inventory confirms allocation and delivery feasibility. Finance validates transaction economics and finance status. Marketing owns acquisition tagging and marketing permission. These are proposed responsibilities for this project.

## 2. Customer qualification carried forward from Step 2

| Profile | Purchase need | Starting budget scenario | BDM qualification question | Next commercial evidence |
|---|---|---:|---|---|
| BF1 | Daily driving with an automatic | ₹13,50,000 on road | Which gearbox, camera and comfort requirements matter after a test drive? | Exact variant fit, full local quotation and driving feedback |
| BF2 | Family upgrade; manual acceptable | ₹11,50,000 on road | Does the configuration meet family seating, luggage and budget needs? | Itemized on-road price and confirmed equipment |
| BF3 | Higher usage with CNG access | ₹13,00,000 on road | Are refuelling access, luggage use and ownership economics practical? | Customer usage assumptions and a configuration-specific comparison |

These are analyst-defined profiles. During a real conversation, replace their starting assumptions with the customer's own budget, usage, purchase horizon and must-haves. Record a reason when a customer is not qualified. Do not create urgency by assuming every enquiry is ready to buy.

## 3. Sales process and stage rules

```mermaid
flowchart TD
    A[Unique enquiry and owner] --> B{Contact permitted?}
    B -->|Yes| C[Conversation and qualification]
    B -->|No| D[Restrict follow-up]
    C --> E{Ready and suitable?}
    E -->|Later| F[Nurture with agreed date]
    E -->|No fit| G[Lost with reason]
    E -->|Yes| H[Test drive and feedback]
    H --> I[Itemized quotation]
    I --> J{Customer decision}
    J -->|Book| K[Booking and allocation]
    J -->|Decline| G
    J -->|More time| F
    K --> L{Finance and vehicle ready?}
    L -->|Yes| M[Delivery and contribution]
    L -->|No| N[Escalate dependency]
    N --> K
```

Stage definitions are supplied in `data/stages.csv` and the workbook's **Stage rules** sheet. A booking is an open opportunity. **Delivered** is the commercial won stage. **Lost** includes a cancelled booking with its reason retained. CRM stage classification does not replace financial revenue recognition.

The workbook flags basic stage evidence. Its dropdowns do not enforce every transition or permission rule. The BA handoff includes implementation and acceptance testing of the full stage gates in the selected CRM.

## 4. Lead intake, deduplication and assignment

1. Match a returning customer by a verified contact key. Keep the original enquiry and source history. In this sample, unique demo email identifies the customer; the project customer ID is the stable analytical key.
2. Create one opportunity for one distinct vehicle purchase intent. Repeated calls or ad-form submissions for that intent are activities on the same opportunity. A genuinely separate purchase can create another opportunity linked to the same customer.
3. Record first enquiry source and campaign. Retain later touchpoints as activities rather than overwriting acquisition history. First-source attribution is a reporting convention, not proof that the channel caused the sale.
4. Assign one accountable sales owner. Use capacity, language, product fit and availability when configuring a live routing rule. The sample rotates three owner codes only to demonstrate assignment.
5. Record enquiry contact permission separately from marketing opt-in. Unknown permission requires validation. A do-not-contact flag suppresses routine follow-up.

Customer name, locality, contact channel and permission sit in the **Customers** register. Budget, model/variant, usage, horizon and competitor preference sit on the **Opportunities** register because they describe the purchase intent.

## 5. Proposed service rules

| Trigger | Proposed action | Owner and escalation | Completion evidence |
|---|---|---|---|
| New enquiry | Make the first attempt within 30 staffed minutes | Sales owner; sales manager reviews breached routing | Timestamped attempt and outcome |
| Customer responds | Capture a substantive conversation separately | Sales owner | Conversation notes and qualification fields |
| Open opportunity | Maintain one designated next action with a due date | Sales owner; sales manager resolves uncovered cases | Valid next-action ID pointing to an open task |
| Test drive | Confirm exact configuration and appointment, then capture attendance and feedback | Sales owner and test-drive coordinator | Scheduled date, attended/no-show outcome and fit feedback |
| Quote issued | Record itemized total, validity, evidence ID and confirmed terms | Sales owner | Reconciled dated quote linked as the current quote |
| Booking received | Verify finance, stock allocation and promised delivery | BDM, finance and inventory | Booking record, status and feasible commitment |
| Stage unchanged for more than 7 days | Review the reason and requalify timing | Sales owner; BDM escalates a commercial dependency | Updated blocker and next action |
| Lost or cancelled | Capture reason and stop routine sales chasing | Sales owner; BDM reviews patterns | Loss/cancellation date and coded reason |
| Delivered | Reconcile all contribution inputs | Finance and BDM | Delivered order and complete finance inputs |

Thirty minutes, seven days, and the 10:00–19:00 Monday–Saturday calendar are proposed project settings. They are editable and have not been validated against a dealership's staffing. No holiday calendar is assumed. First attempt and first substantive response are different events; an unanswered call does not establish customer engagement.

## 6. Daily BDM routine

**Before opening:** Review uncovered opportunities, response breaches, today's test drives and open bookings. Reassign an unavailable owner. Confirm that inventory can support promised appointments and deliveries.

**During the day:** Sales owners complete the actual task, record its outcome and nominate the next task. For quoted buyers, compare exact configuration, registration location, full price, finance terms and delivery availability. Escalate stock or finance constraints with the relevant function.

**At close:** Reconcile completed appointments, issued quotes, bookings, cancellations and deliveries. Review overdue follow-up and unresolved ownership. Finance completes delivered economics; a blank cost must not become a zero-profit or zero-cost assumption.

**Weekly:** Examine sufficiently mature source and buyer-profile cohorts, coded losses and cancellations. Customer explanations, stock, finance, offer changes and customer mix are competing explanations for a conversion difference. Choose the next investigation before changing spend or discounts.

## 7. Three worked BDM decisions

### OPP004 — Protect an open booking

The sample customer is a BF1 automatic buyer. The opportunity is **Booked**, with **Documents pending** finance and **Allocation pending** stock. Sales owner 1 remains accountable.

The BDM coordinates finance documents and a confirmed vehicle allocation, then communicates a feasible delivery date. Generating another lead for this case does not resolve its delivery dependency. The order stays open until delivery; its booking value is not profit.

### OPP007 — Restore ownership of the next decision

This opportunity is **Quote sent**, has an expired sample quotation and no designated next action. The customer is not automatically a lost sale.

The sales manager assigns a dated follow-up. The owner reconfirms customer timing and obtains current matched terms before refreshing the quote. Any discount requires a contribution review; a broad price reduction is not justified by the missing task.

### OPP016 — Catch a response breach hidden by a future task

This recent enquiry is **New**, has no logged first attempt and already exceeds the proposed staffed-time SLA. A future follow-up task exists.

The sales manager checks routing and staffing, assigns an immediate response and records its outcome. This is why the work queue exposes both **Follow-up status** and **Response SLA**. A future appointment does not erase an earlier response failure.

All three are demonstration cases from the constructed dataset. No real customer or employee performance is asserted.

## 8. What the baseline tells us

The sample contains 60 enquiries with a full 30-day observation window and 20 recent enquiries. Sixteen of the 60 mature enquiries reach delivery within that window, giving **26.7% delivered conversion**. The 23 booking events include 16 deliveries, five still-open bookings and two cancellations.

There are 12 overdue next actions and seven missing next actions at the cutoff. The BDM's first proposed action is to repair follow-up coverage and resolve booked delivery dependencies. These counts demonstrate the method. Their causes require validation in local records and customer conversations.

The ₹9,20,000 sample contribution uses assumed finance inputs. It excludes fixed overhead and acquisition/implementation spending. It is neither dealership net profit nor measured uplift. Booked or quoted amounts do not enter this delivered contribution.

## 9. Decisions recorded

| ID | Decision made | Why it matters |
|---|---|---|
| D14 | Maintain customer and opportunity identities separately. | A customer can have repeated enquiries and more than one purchase intent. |
| D15 | Keep Booked open; classify Delivered as won. | A deposit or accepted quotation does not establish delivered contribution. |
| D16 | Measure first attempt in staffed minutes and log engagement separately. | After-hours enquiries and unanswered attempts are treated consistently. |
| D17 | Use a fixed 30-day window only for fully observed acquisition cohorts. | Recent leads cannot depress the baseline merely because time has not elapsed. |
| D18 | Reference the current quote and designated next action by stable IDs. | Follow-up and terms remain attached to the right opportunity. |
| D19 | Address uncovered follow-up and delivery dependencies first in this sample. | These are concrete operating issues to inspect before adding acquisition spending. |
| D20 | Keep operational examples separate from national reported data. | The project does not infer a dealership's volume or margin from Mahindra's scale. |

## 10. Role handoff

**BA:** Validate the actual process with stakeholders in Miro. Use the field dictionary, stage gates, exception rules and worked cases to develop requirements and Jira acceptance criteria. A full BRD/FRD follows the validated problem and chosen change.

**Data analyst:** Validate keys, chronology, stage events, cohort maturity, cancellations and contribution completeness. Rebuild the defined metrics in SQL/Power BI and investigate source, buyer-profile and stock/finance differences.

**Marketing analyst:** Carry source and campaign IDs through to qualification and delivery. Add authorized spend and attribution data before calculating acquisition economics. Respect marketing permission separately from enquiry follow-up.

**BDM:** Validate local customer needs, competing terms and transaction economics, then prioritize an intervention with a measurable success rule. No sales or profit improvement is claimed before implementation and evaluation.
