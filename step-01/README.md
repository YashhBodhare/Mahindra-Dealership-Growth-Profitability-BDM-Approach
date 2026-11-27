# Mahindra dealership growth analysis

**Owner:** Yash Bodhare  
**Workstream:** BDM Step 1  
**Market:** Mumbai–Thane  
**Research date:** 28 November 2026

This step establishes the commercial mandate and a reproducible public baseline. It contains 16 manufacturer UV sales rows for October 2025 and October 2026, H1 automotive financial comparisons, an eight-item BDM decision log, and the data rules for later dealership analysis.

The commercial question is which customer opportunities and selling actions can increase contribution from delivered vehicles. National demand supplies context; actual local demand and economics require local evidence.

## Start here

- Read [the commercial mandate](docs/01_commercial_mandate.md).
- Review [the BDM decisions](docs/decision_log.csv).
- Inspect [source data](data/public/mahindra_uv_sales_oct_2025_2026.csv) and [derived family comparisons](data/derived/mahindra_uv_family_comparison.csv).
- Consult [source links](docs/source_register.csv), [data availability](docs/data_availability.csv), [assumptions](docs/assumption_register.csv), and [definitions](docs/data_dictionary.csv).
- Run `python scripts/reproduce_baseline.py` using Python 3.10 or later. No third-party dependencies are required.

## Data status

Public figures are manufacturer-reported national data. The source report states its monthly figures are unaudited. Derived groupings retain the underlying row IDs. Local quotations, customer interviews, dealer margins, CRM histories and pilot outcomes have not been collected. Sample CRM generation is a later step and will be identified in every sample record.

The original five model presentation inputs are preserved separately as an unverified reference. Their calculated total is INR 35,700,000; they are not used as actual current dealership economics.

## Analysis boundaries

The XUV3XO and XUV400 group cannot be split into individual model sales from this source. The XUV700/XUV7XO view spans a product transition. Scorpio and Bolero submodels and individual Electric Origin SUVs remain aggregated. A monthly national change does not demonstrate a local cause or a profitability ranking. H1 financials and October sales cover different periods and scopes.

## What this step demonstrates

Commercial framing, source evaluation, data curation, calculation reconciliation, treatment of product transitions, research prioritization and a documented BDM decision process. It does not claim implemented dealership improvements.

## Next step

Build the competitive intelligence workbook and customer purchase briefs. Use dated, matched local variants to examine the offer, finance terms, delivery commitment and customer buying experience.

## AI contribution

AI assisted source discovery, transcription, calculations, code and drafting. Validation includes a visual check of the source table and reproducible reconciliation. The analyst must validate local business context, customer evidence and recommendations before representing them as real outcomes.
