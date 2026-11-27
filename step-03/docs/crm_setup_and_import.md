# CRM setup and import rehearsal

## Tools and completed work

Excel is the working CRM prototype and management review. CSV/JSON files provide a portable data model. HubSpot Contacts and Deals are the reference CRM mapping. This package prepares the configuration and import files; no live account has been changed.

The approach uses Contacts and Deals rather than the separately licensed Lead object. Pipeline counts, custom properties, automation, mandatory stage fields and permissions depend on the account's available features. Use manual tasks and documented stage checks when automation is unavailable.

## 1. Configure the demonstration workspace

Set the account timezone to Asia/Kolkata and use INR for the relevant deal currency. Create or adapt a Deals pipeline named **Mumbai Thane Retail**. The CSV's pipeline and stage labels must match the account's options exactly.

Use these stages in the supplied order: New, Contacted, Qualified, Test drive booked, Test drive completed, Quote sent, Booked, Delivered, Lost, Nurture. Classify **Delivered** as won, **Lost** as lost and all others as open. Nurture is a holding stage with a permitted next-contact date.

If the CRM requires probabilities for open stages, treat them as provisional configuration. This project does not provide calibrated win probabilities or a probability-weighted financial forecast.

## 2. Create and map properties

| CSV column | CRM object/property | Type and handling |
|---|---|---|
| Email | Contact / Email | Unique demo email for each sample customer |
| First name; Last name | Contact / corresponding name fields | Text |
| Project customer ID | Contact / custom project identifier | Text; keep stable |
| Customer locality | Contact / custom locality | Text |
| Enquiry contact permission | Contact / custom permission status | Enumeration: Allowed, Declined, Unknown |
| Do not contact flag | Contact / custom suppression flag | Enumeration: Yes, No; validate suppression in the chosen workflow |
| Deal name | Deal / Deal name | Stable opportunity ID appears in the name |
| Pipeline; Deal stage | Deal / corresponding pipeline fields | Must match configured options |
| Project opportunity ID | Deal / custom project identifier | Text; require uniqueness if the account supports it |
| Data class | Deal / custom data class | `SYNTHETIC_OPERATIONS` |
| Customer brief | Deal / custom buyer profile | BF1, BF2, BF3 |
| Candidate ID; Competitor candidate ID | Deal / custom candidate references | Text linked to Step 2 candidate IDs |
| On-road budget INR | Deal / custom customer budget | Number; this is not deal Amount or profit |
| Annual usage km | Deal / custom annual usage | Number |
| Purchase horizon days | Deal / custom purchase horizon | Number |
| Project lead source | Deal / custom acquisition source | First recorded source; preserve later activity separately |
| Project owner code | Deal / custom owner code | Map SO1/SO2/SO3 to actual users separately before assigning Deal owner |

The canonical CSVs contain additional fields and event history. The contact/deal mapping CSV is a selected snapshot for import practice. It does not import every canonical field or recreate the 413 historical activities and historical stage transitions.

## 3. Rehearse five varied records

Use `data/hubspot_trial_five_demo.csv` first. It contains Booked, Quote sent, New, Contacted and Qualified cases. In the import flow, choose a contact-and-deal import and map every header to the correct object's property. Skip columns that have not been configured rather than mapping them to an unrelated default field.

Expected result: **five contacts, five deals, five correct contact/deal associations**, all with the sample data-class label. Review the mapping, stage labels and any import errors. No activity history or consent evidence is created by this import.

Only after that review, import the full contact/deal snapshot into the demonstration workspace. Do not activate customer communications, marketing enrolment or unrelated automation for these sample records.

## 4. Preserve identifiers when updating

For contacts, use the unique Email or the CRM's actual exported Record ID. For deals, use the actual exported Record ID, or a supported custom unique-value property. `OPP001` is a project ID; it is not a fabricated HubSpot Record ID.

After a successful first import, export the actual CRM record IDs and store the crosswalk with the project IDs. Use those IDs for updates. Re-running a create-only deal import can create duplicates even if deal names look the same.

## 5. Configure the operating views

| Saved view | Filters and fields | Action |
|---|---|---|
| New enquiries awaiting response | New stage; owner; enquiry time; response attempt and SLA | Assign and respond |
| Follow-up exceptions | Missing/overdue designated task; owner; buyer profile | Assign or complete the next action |
| Open bookings | Booked stage; finance; stock; promised delivery | Resolve the outstanding dependency |
| Quotations needing review | Quote sent; quote validity; customer budget; matched competitor | Reconfirm terms and timing |
| Mature acquisition cohorts | Enquiry date and fixed observation window | Review consistent delivery conversion |

The workbook implements these calculations offline. CRM-native views and automated staffed-hour timers require the relevant fields and logic to be configured and tested. Use the exported event history for historical cohort analysis; importing a current-stage snapshot does not backdate the CRM's native stage history.

## 6. Acceptance checks for the BA handoff

- A repeated enquiry for the same purchase intent updates the existing opportunity rather than creating an extra counted lead.
- A Booked opportunity remains open and is not counted as a delivered sale.
- A denied permission or do-not-contact flag prevents routine follow-up.
- Completing the designated task without appointing a replacement exposes the missing next action.
- A quote with a missing cost component has no plausible cash total; a confirmed zero remains valid.
- A delivered order with a missing finance input cannot produce a complete contribution total.
- A recent enquiry remains outside the mature conversion denominator until the full window elapses.
- Stage evidence and current quote/task links remain attached to the same IDs after sorting or import.

## Product references

The mapping and unique-identifier guidance was checked against HubSpot's official documentation on 28 November 2026:

- [Format import files](https://knowledge.hubspot.com/import-and-export/set-up-your-import-file)
- [Set up and manage object pipelines](https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines)

These references describe import mechanics. They do not supply the sample customer, sales or financial figures.
