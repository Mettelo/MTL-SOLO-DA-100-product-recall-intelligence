# Product Recall Intelligence — Project brief

**Project:** MTL-SOLO-DA-100 · **Stakeholder:** Product Quality Lead · **Role:** Retail quality / operations analyst

## Business context
A retailer's supplier assurance team is reviewing publicly issued consumer product recall notices to decide which product-safety themes should receive additional assurance questions. A notice can refer to several hazards and products, so treating JSON child records as individual recalls would inflate the number of notices. The source also lacks a sales or exposure denominator, making recall counts unsuitable for estimating product risk rates.

## Assignment
Create a 2025 recall intelligence assessment that identifies recurring coded hazard themes and broad product categories, then recommend up to three supplier assurance priorities based on the number and recurrence of distinct published recall notices.

## Scope
US Consumer Product Safety Commission published recall notices dated 1 January–31 December 2025. Count distinct RecallID, with separate hazard and product tag mappings. Use factual categorical labels only; no injury/casualty detail, consumer contacts, images, exposure estimates or product defect-rate comparisons.

## Analytical requirements
1. Establish a unique recall-date dataset and count distinct notices by month, including a zero month only where complete source coverage supports it.
2. Categorise hazard and product descriptions into documented, consistent labels; preserve unknown or ambiguous cases and avoid multiplying hazard × product children.
3. Identify the recurring known hazard themes and broad categories using distinct-recall counts and shares of all notices. Quantify unknown coverage; multi-label counts may overlap.
4. Select up to three assurance themes using count and recurrence across months, explain the data caveats and identify a supplier evidence question for each.

See [data access](../data/DOWNLOAD_GUIDE.md), [deliverables](DELIVERABLES.md), [acceptance criteria](ACCEPTANCE_CRITERIA.md) and [submission guide](../submission/SUBMISSION_GUIDE.md).
