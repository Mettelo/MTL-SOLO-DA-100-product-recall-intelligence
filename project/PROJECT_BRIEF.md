# Project brief — Consumer Product Recall Intelligence

## Commission and problem
**Your role:** Retail · product safety / quality analyst. You are the solo analyst reporting to the **Product Quality Lead** in a simulated commission using authentic published data.

A retailer's quality lead can commission three supplier assurance themes. Public recall notices contain multiple hazards and product descriptions; simply counting JSON rows can inflate totals. Build a consistent 2025 notice-level count and coded themes, identify recurring issues for review, and avoid implying defect rates or individual harm.

## Decision and outcome
Rank non-Unknown hazard codes by distinct recall count (tie alphabetical), show share and number of months present. Select up to three supported hazard themes; if missing coding is substantial, recommend an additional data-quality review rather than treating Unknown as a hazard priority. For each give a supplier assurance question, documentation request and monitoring cadence.

## In scope
US CPSC recalls dated 1 Jan–31 Dec 2025; recall notices, not market exposure or product defect rate; no injury detail, consumer contacts or images.

Out of scope: work requiring team members, paid services or production infrastructure, unapproved data substitution, fabricated outcomes, and unsupported causal or individual-level conclusions. The dataset represents the specified published source, not a real engagement with its publisher.

## Required business questions
Q1. How many unique notices were published per month in 2025?

Q2. Which coded hazard themes have largest distinct notice counts?

Q3. Which broad product categories appear most frequently?

Q4. How many notices have missing/unknown hazard or product category coding?

Q5. Which three themes warrant supplier assurance review, and what evidence should be requested?

## How to work
1. Download JSON response and expand only RecallID, RecallNumber, RecallDate and separate arrays. Excel Power Query: create base query of IDs/dates; create reference queries for Hazards and Products separately, expand only one array per query.
2. Use project/HAZARD_CODING_GUIDE.md to build categorical mapping. Keep a record of rule and review flag; do not use full prose as chart category. Assign Unknown when no supported label.
3. De-duplicate pair keys, group distinct IDs by code; calculate shares against base count. Create month table with all 12 months, left join counts only after confirming complete response.

See [calculation and output specification](ANALYSIS_SPECIFICATION.md), [deliverables](DELIVERABLES.md), [acceptance criteria](ACCEPTANCE_CRITERIA.md) and [data download guide](../data/DOWNLOAD_GUIDE.md).
