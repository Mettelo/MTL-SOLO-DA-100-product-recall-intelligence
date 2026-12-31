# Product Recall Intelligence

**Project:** MTL-SOLO-DA-100 · **Solo project**  
**Career focus:** Retail quality / operations analyst · **Stakeholder:** Product Quality Lead

## Business context and problem statement

A retailer's supplier assurance team is reviewing publicly issued consumer product recall notices to decide which product-safety themes should receive additional assurance questions. A notice can refer to several hazards and products, so treating JSON child records as individual recalls would inflate the number of notices. The source also lacks a sales or exposure denominator, making recall counts unsuitable for estimating product risk rates.

## Your assignment

Create a 2025 recall intelligence assessment that identifies recurring coded hazard themes and broad product categories, then recommend up to three supplier assurance priorities based on the number and recurrence of distinct published recall notices.

**Scope:** US Consumer Product Safety Commission published recall notices dated 1 January–31 December 2025. Count distinct RecallID, with separate hazard and product tag mappings. Use factual categorical labels only; no injury/casualty detail, consumer contacts, images, exposure estimates or product defect-rate comparisons.

## Data and resources

**Data availability:** The official source is identified; the exact downloaded payload is still pending validation by Mettelo. Use the approved data pack once available or the specified official download if accessible. If neither opens, report the issue before starting.

**How to save the file:** Right-click the exact API link below and choose **Save link as…** (Edge/Chrome on Windows); save with the listed filename. A JSON response opening as text is expected. If the browser will not save the response correctly, use the [file-download commands](data/DOWNLOAD_GUIDE.md#save-the-exact-files-on-windows).

| Save as | Download / source |
|---|---|
| `cpsc_recalls_2025.json` | [Save file / open](https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=2025-01-01&RecallDateEnd=2025-12-31) |

Open the date-filtered CPSC recall API response and save the JSON as `cpsc_recalls_2025.json`. Required fields: RecallID, RecallNumber, RecallDate, product type/category or short name as needed, and hazard names or descriptors. Use the [hazard coding guide](project/HAZARD_CODING_GUIDE.md) for consistent factual labels. If API access fails, use the official API documentation and the same date filter or request the Mettelo pack; do not substitute a partial sample.

**Publisher:** [Source and documentation](https://www.cpsc.gov/Recalls/CPSC-Recalls-Application-Program-Interface-API-Information) · **Alternative access:** [Publisher or documented alternative](https://catalog.data.gov/dataset/cpsc-recalls-data-service). [Detailed download guide](data/DOWNLOAD_GUIDE.md) · [Source/access status](data/ACCESS_VERIFICATION.md).

**Attribution and handling:** US CPSC public federal factual recall data (data.gov public-domain listing); cite CPSC, dates and RecallID; avoid third-party photos, text reproduction and trademarks. Keep restricted or large original inputs outside the delivery repository; provide source links or an approved accessible data path instead.

## Analytical requirements

Your approach is your decision. Your work must address the following questions and evidence requirements:

1. Establish a unique recall-date dataset and count distinct notices by month, including a zero month only where complete source coverage supports it.
2. Categorise hazard and product descriptions into documented, consistent labels; preserve unknown or ambiguous cases and avoid multiplying hazard × product children.
3. Identify the recurring known hazard themes and broad categories using distinct-recall counts and shares of all notices. Quantify unknown coverage; multi-label counts may overlap.
4. Select up to three assurance themes using count and recurrence across months, explain the data caveats and identify a supplier evidence question for each.

## Tools and approach

You may use any suitable analytical or reporting tools, including Excel, Power BI, Tableau, SQL, Python, R, Google Sheets, or a combination. A dashboard is not mandatory if an analytical report communicates the required evidence clearly. No specific language, software licence, dashboard layout or file format is prescribed. The submitted analytical work must be editable or reproducible with the chosen tools; a screenshot alone is not sufficient.

## Expected deliverables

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

## Acceptance criteria

The project is complete when all three outcomes are present and the following evidence can be reviewed:

- Unique 2025 recall IDs and monthly counts reconcile to the filtered base; out-of-range or duplicate records and missing data are documented.
- Hazard and product mappings are separately deduplicated; unknowns are explicit and no cross-join inflation occurs. Individual tag counts cannot exceed base distinct notices.
- Coding rules are consistent and representative source notice checks support the labels. Theme priorities use documented counts/recurrence and quantify coding coverage.
- Recommendations are supplier-review questions, not claims about true incident rates, defect risks or product safety rankings. No personal contact or injury-detail data appear in outputs.
- The chosen approach is reproducible or auditable from accessible working files and sources; key figures in the decision product match the analysis. Record representative independent source checks and material limitations in a location the reviewer can identify.
- The submission is accessible to authorised Mettelo reviewers, and no unauthorised personal/restricted material or fabricated result is included.

## How to submit

1. Accept the Mettelo GitHub organisation invitation. Open your assigned delivery repository under [Mettelo](https://github.com/orgs/Mettelo/repositories), or create a **private repository owned by Mettelo** if you have permission. Recommended name: `MTL-SOLO-DA-100-<github-username>`. Use the assigned name if provided. If you cannot select Mettelo as owner, request provisioning rather than using a personal namespace.
2. Complete the analysis in your delivery repository, not in this master challenge. Organise your work so a reviewer can locate the three deliverables, source references, calculations and evidence. The provided folders and CSV headers are optional starting points, not a requirement to create separate files for every check.
3. Include a clear README in your delivery repository with the problem, tools used, source and version/access details, how to reproduce or inspect the analysis, links to the three deliverables, and any limitations or external/AI assistance. Commit your authored work; do not commit restricted or personal source data. Tag the final commit `v1.0-mettelo-submission`.
4. Submit the repository URL, tag and final commit SHA through the designated Mettelo submission channel; ensure Mettelo reviewers can access all necessary materials. See [submission guide](submission/SUBMISSION_GUIDE.md).

---

[Project brief](project/PROJECT_BRIEF.md) · [Deliverables](project/DELIVERABLES.md) · [Assessment rubric](project/ASSESSMENT_RUBRIC.md) · [Data access](data/DOWNLOAD_GUIDE.md) · [Submission guide](submission/SUBMISSION_GUIDE.md)
