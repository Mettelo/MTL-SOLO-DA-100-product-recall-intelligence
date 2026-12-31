# Project brief — Consumer Product Recall Intelligence

Commissioner: Product Quality Lead. A retailer's quality team wants a practical monitoring dashboard to prioritise consumer-product hazard themes for supplier checks using publicly reported US recalls.

## Decision
Select three hazard or product-category themes for supplier quality review and define monitoring follow-up.

## Scope and boundaries
US CPSC recalls dated 1 Jan–31 Dec 2025; recall notices, not market exposure or product defect rate; no injury detail, consumer contacts or images.

## Requirements
Q1 — How many unique recalls occurred by month?

Q2 — Which hazard labels occur most often?

Q3 — Which product categories appear frequently?

Q4 — Which hazard/category counts are affected by missing tags?

Q5 — Which supplier checks should be established?

## Required method
1. Parse JSON response; filter exactly 2025 by RecallDate, validate distinct RecallID; keep dates and factual categories only.
2. Create distinct recall-hazard and recall-product-category bridge rows using the [hazard coding guide](HAZARD_CODING_GUIDE.md); map blank to Unknown; avoid exploding both arrays into a cross join.
3. Count distinct recalls monthly, by hazard and product category; calculate share = distinct tagged recalls/total unique recalls; multi-tag shares may exceed 100% when summed.
4. Identify persistent and concentrated hazard themes; use source recall detail for five verification samples, not images or injury narratives.
5. Recommend three supplier review themes, owner and monitoring metric, recognising no denominator for product risk.

## Acceptance
See [criteria](ACCEPTANCE_CRITERIA.md) and [deliverables](DELIVERABLES.md).
