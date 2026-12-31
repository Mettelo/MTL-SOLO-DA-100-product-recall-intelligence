# Local build guide

## Choose your workflow

- Excel: Data > Get Data > From Text/CSV, JSON or Workbook. For semicolon CSV set delimiter; for JSON expand list/record in Power Query. Save original data separately and add calculated columns/pivots on new sheets. LibreOffice works for CSV; use Python to flatten JSON if needed.
- Python: install Python 3, then optionally `python -m pip install pandas openpyxl matplotlib`. Place your notebook/script in analysis/ and use relative paths. Export CSV with headers and without row index. No cloud credential needed.
- SQL: import a clean CSV into a local engine (DuckDB/SQLite); retain import steps, SQL file and exported results.

## Exact project workflow
1. Download JSON response and expand only RecallID, RecallNumber, RecallDate and separate arrays. Excel Power Query: create base query of IDs/dates; create reference queries for Hazards and Products separately, expand only one array per query.
2. Use project/HAZARD_CODING_GUIDE.md to build categorical mapping. Keep a record of rule and review flag; do not use full prose as chart category. Assign Unknown when no supported label.
3. De-duplicate pair keys, group distinct IDs by code; calculate shares against base count. Create month table with all 12 months, left join counts only after confirming complete response.

**Scope**: US CPSC recalls dated 1 Jan–31 Dec 2025; recall notices, not market exposure or product defect rate; no injury detail, consumer contacts or images.

**Illustrative calculation:** A recall with electrical and fire tags counts once overall and once in each relevant tag, so total tag counts may exceed recall count.

**Output contract:** [analysis specification](ANALYSIS_SPECIFICATION.md) and [deliverables](DELIVERABLES.md). Export exact required CSVs, not just screenshots. Record excluded rows, preserve source and rerun workflow.