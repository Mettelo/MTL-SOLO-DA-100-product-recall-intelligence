# Consumer Product Recall Intelligence

**Project:** MTL-SOLO-DA-100 · **Solo** · Retail · product safety / quality analyst · **Level:** beginner–intermediate · **Estimated effort:** 7–10 hours

## 1. The case study

You are the analyst commissioned by the **Product Quality Lead**. A retailer's quality team wants a practical monitoring dashboard to prioritise consumer-product hazard themes for supplier checks using publicly reported US recalls.

**Business decision:** Select three hazard or product-category themes for supplier quality review and define monitoring follow-up.

This is a simulated business commission using real public data, not a claim of work commissioned by the data publisher. One participant owns all stages; no team, paid cloud service or advanced machine learning is required.

**Scope:** US CPSC recalls dated 1 Jan–31 Dec 2025; recall notices, not market exposure or product defect rate; no injury detail, consumer contacts or images.

## 2. Get the data first

## Exact input files

| Local filename | Official source |
|---|---|
| `cpsc_recalls_2025.json` | [Open/download](https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=2025-01-01&RecallDateEnd=2025-12-31) |

**Publisher page:** [Source and documentation](https://www.cpsc.gov/Recalls/CPSC-Recalls-Application-Program-Interface-API-Information)

**Fallback:** [Publisher or documented alternative](https://catalog.data.gov/dataset/cpsc-recalls-data-service)

**Expected size/scope:** One year of JSON notices; small relative to full historical feed.

Click API URL; save response as cpsc_recalls_2025.json; use browser Save As or downloaded file. If API is unavailable, use CPSC API information from data.gov and retry with date filters; search https://www.cpsc.gov/Recalls by date to manually validate records, not substitute a partial sample without approval.

**Required data fields:** RecallID, RecallNumber, RecallDate, Products[].Type/CategoryID or Name if needed, Hazards[].Name (or hazard descriptor per guide), Remedies[].Name; keep only necessary factual labels.

**Licence and attribution:** US CPSC public federal factual recall data (data.gov public-domain listing); cite CPSC, dates and RecallID; avoid third-party photos, text reproduction and trademarks.

**Data readiness (31 December 2026):** SOURCE ROUTE IDENTIFIED — official JSON response was observed; full original payload has not been saved or imported in this workspace. Before participant release, Mettelo should validate the download/import and optionally upload a fixed source pack.


Read [download guide](data/DOWNLOAD_GUIDE.md) and [data access verification](data/ACCESS_VERIFICATION.md) before importing. If the file is unavailable, follow the fallback above and contact Mettelo only if both routes fail; do not invent the dataset. Raw data goes in `data/raw/`. 

## 3. Questions to answer

Q1 — How many unique recalls occurred by month?

Q2 — Which hazard labels occur most often?

Q3 — Which product categories appear frequently?

Q4 — Which hazard/category counts are affected by missing tags?

Q5 — Which supplier checks should be established?

## 4. How to complete the project

1. Parse JSON response; filter exactly 2025 by RecallDate, validate distinct RecallID; keep dates and factual categories only.
2. Create distinct recall-hazard and recall-product-category bridge rows using the [hazard coding guide](project/HAZARD_CODING_GUIDE.md); map blank to Unknown; avoid exploding both arrays into a cross join.
3. Count distinct recalls monthly, by hazard and product category; calculate share = distinct tagged recalls/total unique recalls; multi-tag shares may exceed 100% when summed.
4. Identify persistent and concentrated hazard themes; use source recall detail for five verification samples, not images or injury narratives.
5. Recommend three supplier review themes, owner and monitoring metric, recognising no denominator for product risk.

**Illustrative calculation (fictional numbers):** A recall with electrical and fire tags counts once overall and once in each relevant tag, so total tag counts may exceed recall count.

Recommended tools: Excel/LibreOffice for small CSVs, Power Query for JSON and workbooks, or Python/pandas or SQL. Choose one reproducible workflow; Power BI is optional for visuals, not a requirement.

## 5. Deliverables

| ID | Deliverable and exact submission location | Minimum acceptance |
|---|---|---|
| D1 | `docs/01-discovery/analysis_plan.md` + completed `data/source_manifest.csv` | Decision, Q1–Q5, scope, source URLs, actual download date and version, row counts, exclusions and data limitations. |
| D2 | `analysis/analysis.xlsx`, `analysis/analysis.ipynb` or `analysis/analysis.sql` plus import/run instructions; `data/processed/clean_data.csv` | Repeatable source-to-clean-to-output workflow; cleaned grain: one recall ID for total; separate recall × distinct hazard/category tags; fields as specified below. |
| D3 | `outputs/summary.csv` + `outputs/report.pdf` (or `report.md`) + editable analysis file | All Q1–Q5 answered with correct values, counts, denominators; three relevant visuals: Monthly recall counts, leading hazard tags, product categories. |
| D4 | `docs/03-validation/test_results.csv` + `outputs/quality_log.csv` | T1–T5 passed or exception justified; at least five traced source checks; corrections/exclusions logged. |
| D5 | `outputs/recommendations.md` | 2–3 decision-ready actions, each with evidence, owner, timeframe, follow-up KPI and limitation. |
| D6 | `submission/FINAL_SUBMISSION.md` | Link to own repo/workspace; run instructions, file links, source credit and self-assessment; no raw restricted files. |

Clean CSV columns: `recall_id,recall_number,recall_date,month`.

Summary CSV columns: `dimension,label,distinct_recalls,share_of_recalls,rank`.

Quality log columns: `check_id,issue,affected_rows,action,evidence`.


## 6. Acceptance and success

T1 — Only 2025 dates and unique recall IDs in base.

T2 — Bridge keys unique; missing tags explicitly Unknown.

T3 — Tag counts distinct recall ID and ≤ overall count individually.

T4 — Monthly unique recall totals reconcile; five source checks.

T5 — No hazard occurrence rate, casualty statistics or risk ranking without exposure denominator.

Success means evidence is complete, traceable, repeatable and actionable. No target business improvement is assumed from historical data. Read [acceptance criteria](project/ACCEPTANCE_CRITERIA.md) and [assessment rubric](project/ASSESSMENT_RUBRIC.md).

## 7. Where to work

- [Getting started](project/GETTING_STARTED.md) and [local build](project/LOCAL_BUILD_GUIDE.md)
- [Business context](project/BUSINESS_CONTEXT.md) and [project brief](project/PROJECT_BRIEF.md)
- [Data sources](data/DATA_SOURCES.md), [download guide](data/DOWNLOAD_GUIDE.md), [source register](data/SOURCE_REGISTER.md)
- [Deliverables](project/DELIVERABLES.md), [traceability](project/REQUIREMENTS_TRACEABILITY.md), [success metrics](project/SUCCESS_METRICS.md)
- [Analysis](analysis/README.md), [outputs](outputs/README.md), [tests](tests/README.md)

## 8. Submission

Use your own authorised workspace/repository; preserve the original Mettelo brief. Complete [submission guide](submission/SUBMISSION_GUIDE.md) and [final submission](submission/FINAL_SUBMISSION.md). Do not share private data, raw restricted files or credentials. Credit Mettelo as the project brief and the original publisher as data source.
