# BDM Step 4 — Diagnosis and commercial prioritization

Prepared by Yash Bodhare. Mumbai–Thane. Fixed source snapshot: 28 November 2026, 00:00 IST.

## Decision

Prioritize follow-up coverage and reconcile overdue booked deliveries before proposing an increase in acquisition spending or a broad price change. Prepare a prospective owner-reminder pilot once the process, eligibility and economics have been validated.

## Deliverables

- [BDM recommendation](docs/bdm_recommendation.md): observed sample patterns, alternatives, priorities and evidence gaps.
- [Priorities and pilot workbook](Mahindra_BDM_Step_04_Priorities_and_Pilot.xlsx): four sheets covering decisions, pilot arithmetic, case evidence and hypotheses.
- [Pilot brief](docs/pilot_brief.md): proposed test design, eligibility, outcome definition, costs and decision rules.
- [Role handoff](docs/role_handoff.md): business inputs and acceptance checks for BA, analytics and marketing.
- [Case evidence CSV](data/case_evidence.csv) and [diagnosis JSON](data/diagnosis.json): traceable opportunity-level inputs and results.
- [Pilot results template](data/pilot_results_template.csv): header-only structure; no trial results are populated.

## Findings

There are five overdue bookings, four unattempted enquiries past the response target, 19 opportunities missing a next action or carrying an overdue one, and five expired open quotations. These categories overlap. Their union is **26 opportunities**, assigned once to a primary queue: five booking reviews, four initial responses, 16 follow-up cases and one remaining quote review.

The five booking records are 33–38 calendar days past their promised dates. Three already show approved finance and allocated stock; two show both dependencies pending. This is a reconciliation question before it is a causal conclusion about stock or finance.

All operational evidence comes from the labelled sample. Causes, interventions and measured improvements remain to be validated in a live business setting.

## Pilot arithmetic

The workbook's initial assumptions use 20 intervention and 20 comparison opportunities, delivery rates of 30% and 25%, ₹57,500 contribution per additional delivery and ₹12,000 additional fixed pilot cost. These inputs yield one additional delivery and ₹45,500 net additional contribution **as planning arithmetic**.

The rates and costs are illustrative. ₹57,500 is the mean of the 16 synthetic delivered contributions, used only as a starting proxy. It is not a validated marginal margin. The pilot has not run; no financial improvement is reported as an outcome.

## Reproduce

From the repository root:

```bash
python3 bdm/step-04/scripts/analyze_opportunities.py
```

The script reads the adjacent Step 3 snapshot, joins records by stable IDs, derives exception flags and deduplicates primary queues. The workbook independently calculates those flags and planning results. [Return to the master README](../../README.md).
