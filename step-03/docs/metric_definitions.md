# Sales baseline metric contract

All results use `SYNTHETIC_OPERATIONS`. Timestamps are local IST wall time. Cutoff: 28 November 2026, 00:00 IST. Sample enquiries span 1–15 October and 18–27 November 2026. The sample is not a full calendar-month sales total.

## Acquisition cohorts and denominators

An opportunity is one distinct purchase intent, deduplicated by `opportunity_id`. This sample has one opportunity per customer, while the model permits multiple distinct intents per customer. A customer with several activities is still one enquiry.

A lead is **fully observed** when cutoff ≥ enquiry timestamp + observation-window days. Stage events count only when they occur after acquisition and no later than both the window end and the reporting cutoff. Endpoints are inclusive. The default window is 30 calendar days.

All 60 October sample enquiries are fully observed. All 20 November sample enquiries are recent. A mature lead that remains open stays in the mature denominator. Losing a lead or receiving no answer is not a reason to remove it from that denominator.

| Metric | Numerator | Denominator / scope |
|---|---|---|
| Unique enquiries | Distinct opportunity IDs | All acquisition records present by cutoff |
| Qualified within window | Mature leads with a completed Qualified event in the window | Mature enquiries for a qualification rate |
| Test drive booked within window | Mature leads with a Test drive booking event in the window | Mature enquiries for funnel progression |
| Test drive attended within window | Mature leads with a completed Test drive appointment in the window | Mature enquiries for funnel progression |
| Quoted within window | Mature leads with a completed Quote sent event in the window | Mature enquiries |
| Booked within window | Mature leads with a completed Booked event in the window | Mature enquiries; retain subsequent cancellations |
| Delivered conversion | Mature leads with a completed Delivered event in the window | Mature enquiries, including open/lost leads |
| Cancellation count | Orders with status Cancelled and a recorded date | Order status at cutoff; use a stated booking cohort for a rate |
| Overdue next actions | Contactable open opportunities whose designated open task is due before cutoff | All open opportunities at cutoff |
| Missing next actions | Contactable open opportunities lacking a valid designated task/date | All open opportunities at cutoff |
| First-attempt SLA breach | Completed first attempts taking > target staffed minutes, plus unattempted enquiries already beyond target | All enquiry records in this snapshot |
| Delivered contribution in window | Complete contribution for delivered orders linked to mature leads and delivered in their window | Same delivered population used for conversion |

This workbook measures drive progression. It does not relabel completed drives divided by all enquiries as appointment attendance. An attendance rate would require a consistent due-appointment cohort, scheduled outcomes and treatment of cancellations/reschedules.

## Response timing

Business hours are assumed to be 10:00–19:00 Monday–Saturday. Sunday is closed. No holidays are assumed. Business minutes are the overlap between the enquiry-to-attempt interval and staffed intervals. For an unanswered enquiry, the interval ends at the cutoff.

An attempt at exactly 30 staffed minutes meets the proposed 30-minute target. A later attempt breaches it. An unattempted enquiry still within its available response window is Pending. First substantive response is the Contacted event and is retained separately; the attempt metric does not establish engagement.

## Contribution definition

**Net vehicle realization − dealer acquisition cost + recognized incentives + ancillary net income − variable selling/delivery cost.**

All five finance inputs in the sample are assumed on a consistent net-of-recoverable-tax basis. No current tax rate is inferred from the customer quotation. Discounts already reflected in realization are not deducted again. Ancillary amounts are net income, not gross pass-through insurance premium or loan principal.

Only delivered orders generate contribution. Booked and cancelled orders remain blank. A missing input on a delivered order produces `Missing economics`, not a zero. Fixed overhead and acquisition, implementation or carrying costs are excluded here. This is not net profit or pilot ROI.

## Source comparison and refresh

Source attribution is the first recorded enquiry source. Channel conversion differences are descriptive and were deliberately constructed in this sample. They are not treatment effects or evidence for a real budget allocation.

The current quote and next action use explicit foreign keys. One designated next action is exported for each covered opportunity; a production CRM may contain many other tasks. When refreshing, select the relevant next task and preserve its ID. Reconcile all delivered orders and cancellations before adding acquisition spending in a later marketing analysis.

Changing an existing control or input cell recalculates the workbook. Adding source rows requires extending the native tables and the bounded source/formula ranges. The JSON/CSV generator does not rebuild the workbook automatically.
