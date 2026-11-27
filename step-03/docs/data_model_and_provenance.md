# Data model, provenance and refresh

## Record relationships

| Parent | Child | Join and cardinality |
|---|---|---|
| Customer | Opportunity | `customer_id`, one customer to many distinct purchase intents |
| Source | Opportunity | `source_id`, one source to many opportunities |
| Sales owner | Opportunity or activity | `owner_id`, one accountable owner per record |
| Step 2 buyer profile/candidate | Opportunity | `brief_id`, `candidate_id`, `competitor_candidate_id` |
| Opportunity | Activity | `opportunity_id`, one opportunity to many events/tasks |
| Opportunity | Quote | `opportunity_id`, one opportunity to many dated offers |
| Opportunity | Current quote | `current_quote_id` identifies the selected current offer |
| Opportunity | Designated next action | `next_action_id` identifies the one selected open task |
| Opportunity | Order | `opportunity_id`, one order per opportunity in this sample |
| Quote | Order | `quote_id`, the offer associated with the booking |

The sample uses one customer per opportunity and one quote/order per progressed opportunity for clarity. The keys retain the broader customer-to-opportunity and opportunity-to-quote relationships. Repeated purchases, rebookings, multiple quotes and rescheduled appointments require additional records and explicit current/outcome rules during a production refresh.

## Provenance classes

| Item | Origin and treatment |
|---|---|
| Buyer profiles BF1–BF3 | Analyst-defined scenarios already established in Step 2 |
| Candidate IDs, variant names and public price anchors | Step 2 reference snapshot retained in `data/step2_reference.json` |
| Customers, opportunities, owners, campaigns and event timestamps | Constructed operational records, labelled `SYNTHETIC_OPERATIONS` |
| Quote components and totals | Sample offers, not dealer quotations; evidence IDs start `DEMO-QUOTE-` |
| Realization, acquisition cost, incentives, ancillary income and variable costs | Assumed finance inputs on a consistent stated basis |
| Conversion, follow-up and contribution metrics | Derived from the constructed records under the metric contract |
| CRM product mechanics | Official HubSpot documentation linked in the setup guide |

National reported Mahindra figures remain in Step 1. They are not a source for this dealership's sample volumes or margins. The operational baseline is a workflow demonstration rather than a local market estimate.

## Generation design

`scripts/generate_sample.mjs` deterministically creates four source groups, each with 15 October and five November opportunities. Historical stage outcomes are deliberately specified to exercise delivery, open booking, cancellation, loss, nurture, quote expiry and follow-up exceptions. Three owner codes and three buyer profiles rotate through the sample. No sampling from real customers, market share model or statistical calibration is claimed.

The response target is 30 staffed minutes. The proposed calendar is Monday–Saturday 10:00–19:00, with no assumed holidays. The source generator calculates overlap with staffed intervals; the workbook independently implements the same rule using Excel's Sunday-only weekend code 11. The Python validator checks calendar boundaries and source metrics independently.

## Refresh contract

1. Retain the original acquisition timestamp and stable record IDs.
2. Replace sample records with an authorized, anonymized operational extract as a new evidence layer. Preserve the synthetic version for reproducibility.
3. Validate foreign keys and chronological events. Deduplicate repeated enquiries for the same purchase intent.
4. Identify the current quote and the designated next open task explicitly. Do not rely on row order as a relationship.
5. Reconcile bookings, cancellations and delivered finance inputs with their functional owners.
6. Extend workbook tables and bounded formulas when changing the source row counts. Recalculate and reconcile the summary to source controls.
7. Reassess the observation window and calendar with the business. Keep recent leads outside mature-cohort conversion until enough time has elapsed.

The import CSV is a current contact/deal snapshot. It does not reconstruct historical CRM stage durations. The canonical activity records are the source for this project's event-based analysis.
