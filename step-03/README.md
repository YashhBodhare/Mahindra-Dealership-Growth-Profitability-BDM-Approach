# Mahindra dealership growth project — BDM Step 3

Prepared by **Yash Bodhare**. Market: **Mumbai–Thane**. Scope: XUV 3XO retail opportunities and the three buyer profiles established in Step 2.

## Business problem

The dealership needs to connect enquiries, customer needs, follow-up ownership, competing offers, bookings and delivered contribution. An enquiry count or a high-selling model alone does not tell the BDM where to invest selling effort.

Step 3 establishes a CRM data structure, a working sales queue and a consistent baseline. It follows the commercial mandate and competitive research from Steps 1 and 2.

## What is included

- **CRM workbook:** management review, editable controls, daily work queue, customer register, opportunities, activities, quotations, orders and stage definitions. Table borders, filters and frozen headers are included.
- **80 linked sample customers and opportunities**, 413 activities, 43 sample quotations and 23 orders.
- **BDM playbook:** qualification, ownership, follow-up, exception handling and three worked decisions.
- **CRM setup and import guide:** field mapping and contact/deal CSVs for a HubSpot demonstration account.
- **Metric definitions, data dictionary and validation script** for the BA and data analyst handoff.

## Data treatment

All operational records are labelled `SYNTHETIC_OPERATIONS`. They are designed examples, not Mahindra CRM exports or estimates of a real dealership's performance. Customer names are sample labels and email addresses use `example.invalid`. No actual customers were contacted.

Step 2 buyer profiles and candidate IDs provide the research context. Sample quote amounts and finance inputs remain scenario assumptions. National Mahindra sales and financial figures are not allocated to this dealership.

## Demonstration baseline

The reporting cutoff is **28 November 2026, 00:00 IST**. The proposed observation window is **30 days**.

| Measure | Sample result |
|---|---:|
| Unique enquiries | 80 |
| Fully observed enquiries | 60 |
| Recent enquiries excluded from mature conversion | 20 |
| Booked within 30 days, including subsequent cancellations | 23 |
| Delivered within 30 days | 16 |
| Delivered conversion in the mature cohort | 26.7% |
| Sample delivered contribution in that window | ₹9,20,000 |
| Open bookings at the cutoff | 5 |
| Overdue next actions | 12 |
| Missing next actions | 7 |

The sample patterns were deliberately constructed to exercise the workflow. They support a demonstration of diagnosis and measurement; they do not establish that a real channel, employee or Mahindra model performs better.

## Start here

1. Open `Mahindra_BDM_Step_03_CRM_and_Sales_Baseline.xlsx` and review **BDM review**.
2. In **Work queue**, filter **Follow-up status** for `Missing action` or `Overdue`. Review **Response SLA** separately: a task scheduled for tomorrow does not cure a response breach today.
3. Review `Booked` opportunities against **Stock status** and **Finance status**.
4. Open the linked customer, current quote and order IDs. Amber cells indicate editable inputs; green text identifies quote/order calculations.
5. Read `docs/bdm_operating_playbook.md`, then `docs/crm_setup_and_import.md` for the proposed CRM configuration.

## Reproduce the data checks

From this folder, run:

```bash
python3 scripts/validate_data.py
```

To regenerate the deterministic sample CSVs and JSON with Node.js:

```bash
node scripts/generate_sample.mjs
python3 scripts/validate_data.py
```

The generator refreshes the CSV/JSON source data. It does not rebuild the workbook. The workbook is a delivered snapshot with editable formulas and controls. If source rows are added or removed, extend every affected table and bounded formula range before relying on its summaries. Editing a source value within the supplied tables updates dependent formulas.

## Project structure

| Path | Purpose |
|---|---|
| `data/contacts.csv` | Anonymous sample customer master |
| `data/opportunities.csv` | Purchase intent, ownership, stages and current record references |
| `data/activities.csv` | Response attempts, conversations, appointments and follow-up tasks |
| `data/quotes.csv` | Itemized sample customer quotations |
| `data/orders.csv` | Booking, cancellation, delivery and finance inputs |
| `data/hubspot_contact_deal_demo.csv` | Contact/deal snapshot mapping template |
| `data/hubspot_trial_five_demo.csv` | Five varied cases for a first import rehearsal |
| `data/step2_reference.json` | Buyer profiles and candidate IDs from Step 2 |
| `docs/` | Operating playbook, setup instructions, metric definitions and field dictionary |
| `validation/` | Data and workbook verification results |

## Status and handoff

Completed: offline CRM prototype, structured demonstration records, sales rules, baseline calculations and import preparation. A live CRM account has not been configured or populated.

**BDM problem addressed:** enquiries now have traceable ownership, customer needs, next actions and delivery outcomes in one consistent process. The next BDM investigation is to validate the causes of stalled opportunities and rank interventions using local evidence and finance-approved economics. BA, data analyst and marketing deliverables follow that diagnosis.
