# Mahindra Dealership Commercial Mandate

**BDM Step 1 | Mumbai–Thane | 28 November 2026**  
**Prepared by:** Yash Bodhare  
**Decision audience:** Reference dealership principal, sales manager and finance representative. Stakeholder roles are proposed; stakeholder interviews are a later activity.

## Commercial decision

We will identify which customer opportunities, vehicle configurations and sales actions can improve contribution from delivered vehicles at a Mahindra dealership serving Mumbai–Thane. National demand is the starting context. Local demand, conversion, availability and transaction economics determine a dealership recommendation.

## Problem statement

The dealership needs an evidence-based method to allocate selling effort, acquisition spending and inventory across opportunities. Unit sales and enquiry counts alone cannot establish commercial value. We will connect customer needs, competing offers, CRM progression and delivery economics to select and evaluate a commercially justified intervention.

## Mandate and scope

| Item | Working decision |
|---|---|
| Geography | Mumbai–Thane customer catchments, recorded by locality and postcode. |
| Operating unit | One reference dealership; no actual dealer results or engagement are asserted. |
| Portfolio | Mahindra passenger UV families; source reporting groups retained. Commercial vehicles, tractors and three wheelers are outside this sales workstream. |
| First detailed investigation | XUV 3XO compact SUV buying opportunities and competing Nexon, Brezza, Venue and Sonet variants. |
| Outcome | Incremental contribution from delivered vehicles after attributable intervention costs. |
| Supporting measures | Qualification, test drive attendance, delivered conversion, cancellations, discount cost and stock age. |
| Research periods | October 2026 against October 2025 for model volumes; April–September 2026 against 2025 for H1 financials. |
| Commercial authority | Budget, pricing, inventory and incentive decisions require the actual business owner's authority in a live application. |
| Initial activity | Competitive evidence collection alongside an audit of qualified opportunities, next actions and delivery dependencies. |

## Published baseline

Automotive consolidated revenue rose from INR 53,170 crore to INR 72,144 crore in the corresponding H1 periods, a calculated 35.7% increase. PBIT rose from INR 4,600 crore to INR 5,964 crore, or 29.7%. Reported PBIT margin moved from 8.7% to 8.3%, down 0.4 percentage points. These figures describe the automotive consolidated business [S03].

| National reported UV family | October 2025 units | October 2026 units | Change |
|---|---:|---:|---:|
| Thar and Thar Roxx | 12,029 | 11,956 | -0.6% |
| XUV3XO and XUV400 | 12,389 | 10,904 | -12.0% |
| Bolero | 14,343 | 12,348 | -13.9% |
| Scorpio | 17,880 | 19,353 | +8.2% |
| XUV700 and XUV7XO | 10,139 | 10,254 | +1.1% |
| Electric Origin SUV | 4,842 | 8,523 | +76.0% |
| Marazzo | 2 | 0 | -100.0% |
| **Total including zero rows** | **71,624** | **73,338** | **+2.4%** |

Source rows are from the Sales columns of S01 page 2 and reconcile to S02. The report states that its figures have not been independently verified or audited. These manufacturer figures are national sales context, not Mumbai–Thane retail registrations.

The XUV3XO and XUV400 view combines the source's mixed diesel/electric row and its XUV3XO petrol/CNG row. It cannot establish standalone XUV3XO volume. XUV700 and XUV7XO is an analyst transition view [S04], not an unchanged-model comparison. Scorpio and Bolero submodels and individual Electric Origin SUVs remain unsplit. KUV100 and XUV300 have zero rows in both periods; their percentage changes are undefined.

**BDM interpretation:** The net national increase of 1,714 vehicles includes gains of 3,681 in Electric Origin SUV and 1,473 in Scorpio, offset by declines elsewhere. This directs research toward differences in opportunity and conversion; it does not establish local demand causes or dealer profit rankings.

## Commercial decision log

| ID | Decision | Basis |
|---|---|---|
| D01 | Use delivered vehicle contribution as the first commercial outcome. | Sales counts and bookings need transaction economics and delivery confirmation. |
| D02 | Keep national public data and local dealership operations in separate tables. | National dispatch context cannot establish Mumbai Thane retail demand or dealer margins. |
| D03 | Prioritize a compact SUV competitive and conversion diagnostic. | The XUV3XO and XUV400 combined public group declined 12.0 percent; the individual cause is unresolved. |
| D04 | Investigate Bolero customer fit and conversion before selecting an intervention. | Reported national Bolero volume fell 13.9 percent in this monthly comparison. |
| D05 | Review Scorpio fulfilment as a second commercial opportunity. | Reported Scorpio volume grew 8.2 percent; local stock and contribution remain unmeasured. |
| D06 | Preserve XUV700 and XUV7XO source rows and add a labelled transition view. | Reading the XUV700 zero alone would confuse a product transition with a family demand collapse. |
| D07 | Use sample operational data to demonstrate the proposed CRM process. | Actual lead histories, dealer margins and campaign outcomes have not been supplied. |
| D08 | Set uplift targets and pilot spending after the baseline is established. | Current evidence does not establish a local conversion rate or marginal return. |

All decisions are analytical choices for this project. The CSV decision log includes their status, next evidence and owner. Numerical uplift targets remain dependent on a local baseline or an explicitly labelled scenario.

## Contribution and measurement rules

Working vehicle contribution equals net vehicle realization minus dealer acquisition cost, plus recognized incentives and verified ancillary net income, minus attributable variable selling and delivery costs. Finance must validate tax treatment, incentive reversals and cost allocation. A discount already reflected in realization must not be deducted again. This contribution measure excludes fixed overhead unless explicitly allocated and therefore does not establish dealership net profit.

Pilot value equals incremental contribution before campaign cost, minus incremental campaign spending and other implementation or carrying costs, each counted once. Actual booking and delivery dates remain separate. Conversion comparisons use deduplicated acquisition cohorts and a stated observation period so recent leads are not treated as fully matured.

## Data design

| Layer | Data treatment | Use |
|---|---|---|
| Public reported | Exact values, period, scope and reporting groups preserved. | National sales and financial context. |
| Analyst derived | Formulas and source row membership retained. | Growth, mix and reconciled family comparisons. |
| Supplied reference | Original five model values kept in a separate file. | Reproduce and check the initial arithmetic. |
| Local evidence | Dated competitor quotations, customer explanations and authorized CRM exports. | Validate commercial hypotheses. |
| Sample operations | Later CRM records carry a sample flag and documented generation rules. | Demonstrate the process and exercise analysis. |

We will create the operational dataset after defining the CRM fields. It will include contact, opportunity, activity, quotation, booking, delivery and loss events, with model and variant identifiers. Transaction revenue, discount funding and contribution assumptions will remain explicit. Sample patterns will demonstrate analytical methods; they cannot prove an effect in the real market. No national sales figure will be divided into an invented Mumbai–Thane dealership share.

The original five model inputs total **190 vehicles and INR 35,700,000**, equivalent to INR 3.57 crore under the supplied per-vehicle assumptions. The displayed presentation total of INR 35,650,000 understates that arithmetic by INR 50,000. The source does not substantiate those inputs as current Mahindra dealership sales or profit [U01].

## Responsibilities and next action

The BDM owns the commercial problem, competitive questions, customer qualification and opportunity decisions. Sales provides interaction and delivery histories; finance validates realized economics; inventory representatives validate available configurations and commitments. These are the roles to involve during later elicitation.

**Step 2 is competitive intelligence.** Prepare separate purchase briefs for relevant fuel and transmission choices, select matched variants, collect dated local quotations, and build a competitor response card for each buying situation. The comparison must show evidence collected, gaps and the sales action it supports. CRM configuration follows the agreed qualification and opportunity process.

## Evidence and reproduction

- [S01] [Mahindra October 2026 production sales and export report](https://www.mahindra.com/sites/default/files/2026-11/MonthlyReportOct2026.pdf) — PDF page 2 Sales columns Oct 25 and Oct 26.
- [S02] [Mahindra October 2026 sales release](https://www.mahindra.com/news-room/press-release/en/mahindra-auto-records-highest-ever-suv-domestic-sales-of-73338-vehicles-and-total-volumes-of-131109-in-october-2026) — Domestic passenger vehicle sales summary; release dateline 1 November.
- [S03] [M and M Results Q2 F27](https://www.mahindra.com/news-room/press-release/en/m-and-m-results-q2-F27) — Factsheet Business wise Information Automotive consolidated H1 F27 and H1 F26.
- [S04] [Mahindra XUV 7XO name announcement](https://www.mahindra.com/news-room/press-release/en/hello-mahindra-xuv-7xo-the-new-trendsetter-ready-to-build-on-the-xuv700-legacy) — XUV700 legacy and XUV 7XO announcement.
- [U01] Supplied five model presentation, slides 3 and 5; unverified reference inputs.

The accompanying CSV files preserve source values, classifications and derivations. Run `python scripts/reproduce_baseline.py` from the project directory to recompute the family comparisons and checks. AI assisted research, transcription, calculations and document drafting; source review and numerical checks are recorded in the validation output. Business validation remains necessary for local conclusions.
