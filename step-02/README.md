# Mahindra BDM Step 2 Competitive Intelligence

Prepared by Yash Bodhare | Mumbai–Thane | 28 November 2026

This workstream turns public research into a customer qualification and competitive sales process. It continues the commercial mandate established in Step 1.

## Outputs

- Three analyst-defined buyer briefs with explicit working budgets and usage assumptions.
- Fifteen exact variant candidates across petrol automatic, petrol manual and CNG manual choices.
- Eight local outlet listings across Thane and Mumbai, including within-brand benchmarks.
- Four sales response cards and a local quote collection protocol.
- Five BDM decisions extending the Step 1 decision log.
- A separate Excel workbook with the candidate matrix, live quote and finance comparison, and an illustrative CNG running-cost calculation.

Read [the workbook usage guide](docs/workbook_usage.md), [sales response cards](docs/sales_response_cards.md), [the quote protocol](docs/quote_collection_protocol.md), [decisions](docs/decision_log.csv), and [source links](docs/source_register.csv). Source and scenario data are in the data directory.

## Commercial decisions

For an automatic buyer requiring a documented rear camera, start the comparison with REVX EDGE AT. Retain REVX M(O) AT as a lower advertised price alternative, with equipment checked separately. Keep AMT, DCA/DCT and AT choices explicit and let the customer evaluate them. Use actual usage and purchase costs for CNG discussions. Compare local written offers before drawing a price conclusion. Include appointment convenience and response ownership in the sales offer.

## Evidence status

Public catalogue and outlet information has been reviewed. Buyer budgets and usage are analyst-defined test cases, not interview findings. Six candidate rows contain a verified published variant price; the rest retain missing price values. None is a collected local written on-road quote. Dealer promises are recorded as claims. No dealer contact, customer interview, test drive, actual campaign or sales outcome is asserted.

The CNG calculator uses illustrative fuel prices, consumption, purchase premium and maintenance inputs. It is an undiscounted running-cost illustration, not full ownership cost or a measured brand comparison. Replace assumptions before commercial use. Finance calculations assume monthly repayment and fees paid upfront.

## Reproduce and extend

Run `python scripts/validate_research.py` with Python 3.10 or later. It checks identifiers, source links, buyer/variant relationships, record counts and the illustrative calculation. Workbook validation separately exercises blank inputs, quote reconciliation, expiry, mismatched briefs, finance and payback boundaries.

Next, configure the CRM fields and stages around these qualification needs, competitor variants, objections, appointments, quotations and delivery dependencies. Sample operational records can then be generated with explicit assumptions.

AI assisted source discovery, data curation, drafting and workbook preparation. Source review and numerical checks are recorded; local business validation remains necessary for real outcomes.
