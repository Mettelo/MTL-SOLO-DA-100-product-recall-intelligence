# Analytical requirements — Product Recall Intelligence

## Assignment
Create a 2025 recall intelligence assessment that identifies recurring coded hazard themes and broad product categories, then recommend up to three supplier assurance priorities based on the number and recurrence of distinct published recall notices.

## Scope
US Consumer Product Safety Commission published recall notices dated 1 January–31 December 2025. Count distinct RecallID, with separate hazard and product tag mappings. Use factual categorical labels only; no injury/casualty detail, consumer contacts, images, exposure estimates or product defect-rate comparisons.

## Requirements
1. Establish a unique recall-date dataset and count distinct notices by month, including a zero month only where complete source coverage supports it.
2. Categorise hazard and product descriptions into documented, consistent labels; preserve unknown or ambiguous cases and avoid multiplying hazard × product children.
3. Identify the recurring known hazard themes and broad categories using distinct-recall counts and shares of all notices. Quantify unknown coverage; multi-label counts may overlap.
4. Select up to three assurance themes using count and recurrence across months, explain the data caveats and identify a supplier evidence question for each.

## Expected evidence
### Deliverable 1 — Recall notice and theme analysis
- An editable notice-level dataset with a separate unique recall–hazard mapping and recall–product-category mapping. Produce a monthly recall count table, distinct count and share for each coded theme, and explicit unknown-category coverage.
- Document coding rules, exclusions, deduplication, and representative source notice checks. Retain only factual identifiers/dates and necessary short category labels.

Acceptable format: an editable workbook, SQL project, notebook/script, BI model, or equivalent working analysis with accessible supporting data or source references.

### Deliverable 2 — Product recall intelligence review
- A recall intelligence report or dashboard showing monthly notice counts, recurring known hazard themes and broad category distribution, including the extent of unknown or ambiguous coding. Highlight the evidence behind the three proposed themes.
- Label every count as distinct published recall notices and explain why overlap and lack of exposure denominator prevent product-risk conclusions.

Acceptable format: dashboard, analytical report or presentation, with supporting figures/tables and an accessible export or preview if the authoring platform requires a licence or login.

### Deliverable 3 — Supplier assurance review plan
- A supplier assurance review plan for up to three known themes. For each show actual recall count/share and recurrence, one specific supplier question, evidence to request, accountable quality role and review cadence.

Acceptable format: concise action brief, written recommendations or a clearly labelled recommendation section within Deliverable 2. The three outcomes must be identifiable; they need not be three separate files.

You may use any suitable analytical or reporting tools, including Excel, Power BI, Tableau, SQL, Python, R, Google Sheets, or a combination. A dashboard is not mandatory if an analytical report communicates the required evidence clearly. No specific language, software licence, dashboard layout or file format is prescribed. The submitted analytical work must be editable or reproducible with the chosen tools; a screenshot alone is not sufficient.

The example headers in templates/ are optional structures. Preserve the analytical meaning and coverage of the deliverables, not a particular CSV header order.