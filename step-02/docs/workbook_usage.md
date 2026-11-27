# Using the competitive analysis workbook

## Begin with the commercial decision

Open the BDM decisions worksheet. The three buyer briefs are analyst-defined purchase situations. Their working on-road budgets and annual distance assumptions can be changed in D6:E8. Confirm real customer needs before using these as customer profiles. The research date is B3; quotation expiry checks use this fixed date.

## Review the candidate evidence

Candidates contains 15 shortlisted configurations. Use the candidate ID to select an option in the quotation form. The published price column is an ex-showroom benchmark with its location and date basis. A blank price is unknown. Source IDs travel with the table rows; the adjacent URL is looked up from the source register so it remains linked to the source ID when the candidate table is sorted.

Treat the shortlist as a starting comparison. Equipment, orderability and local budget fit remain to be confirmed. The primary automatic candidate is A01; A02 is a lower advertised price alternative with different equipment. AMT and DCA alternatives remain distinct.

## Enter comparable local quotes

On Quote comparison, select the buyer brief in B3 and the registration city in C3. Choose candidate IDs in B6:D6. The three columns allow the Mahindra option and two alternatives to be compared for the same brief; select other candidates for a different comparison.

Use an outlet ID from Local outlets. Enter dated evidence, the exact-configuration confirmation, quote validity and the end of the promised delivery window. Enter the six cash-price components in rows 17 to 22 and the written quote total in row 24. Use explicit zero only for an item confirmed as zero; otherwise leave it blank. Conditional exchange and finance offers require separate eligibility review.

The form calculates total cash payable and the difference from the written amount. The status in row 29 checks completeness, buyer-brief match, registration city, outlet ID, dates, reconciliation and basic terms. The reconciliation tolerance is F3. A Ready status means the entered evidence is complete for comparison. It does not certify the source document, delivery promise or suitability of the purchase.

Row 30 compares the calculated cash amount with the analyst-defined budget. Budget fit and evidence readiness are separate results. Confirm equivalent insurance and included items before drawing a price conclusion.

## Compare finance terms

Enter down payment, annual reducing-balance rate, whole-month tenor and upfront fees in rows 33 to 36. The form calculates principal, EMI, total loan repayments and acquisition plus finance outlay. Fees are assumed paid upfront. These results exclude residual value and any products or fees not entered.

## Discuss CNG using customer usage

CNG illustration contains invented example inputs, not measured vehicle consumption or current local fuel prices. Replace the inputs with evidence before commercial use. The worksheet calculates fuel costs, annual savings, payback and an undiscounted net saving through the entered holding period. It excludes financing, resale, insurance differences, startup petrol and other unentered costs. It is not full total cost of ownership.

## Record the resulting BDM action

Use the sales response cards and decision log to record what the evidence changes: a different configuration, another test drive, a clarified quote, an availability discussion, or a justified negotiation. CRM fields for those actions will be implemented in the next workstream.

Workbook formulas and input boundaries were tested in the Artifact Tool calculation engine. Exported values and structures were checked; native Excel behaviour has not been independently tested in this environment.
