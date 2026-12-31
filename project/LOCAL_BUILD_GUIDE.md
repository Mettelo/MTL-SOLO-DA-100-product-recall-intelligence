# Local build guide

## Choose your workflow

- Excel: Data > Get Data > From Text/CSV, JSON or Workbook. For semicolon CSV set delimiter; for JSON expand list/record in Power Query. Save original data separately and add calculated columns/pivots on new sheets. LibreOffice works for CSV; use Python to flatten JSON if needed.
- Python: install Python 3, then optionally `python -m pip install pandas openpyxl matplotlib`. Place your notebook/script in analysis/ and use relative paths. Export CSV with headers and without row index. No cloud credential needed.
- SQL: import a clean CSV into a local engine (DuckDB/SQLite); retain import steps, SQL file and exported results.

## Exact project workflow
1. Parse JSON response; filter exactly 2025 by RecallDate, validate distinct RecallID; keep dates and factual categories only.
2. Create distinct recall-hazard and recall-product-category bridge rows using the [hazard coding guide](HAZARD_CODING_GUIDE.md); map blank to Unknown; avoid exploding both arrays into a cross join.
3. Count distinct recalls monthly, by hazard and product category; calculate share = distinct tagged recalls/total unique recalls; multi-tag shares may exceed 100% when summed.
4. Identify persistent and concentrated hazard themes; use source recall detail for five verification samples, not images or injury narratives.
5. Recommend three supplier review themes, owner and monitoring metric, recognising no denominator for product risk.



**Expected cleaned grain:** one recall ID for total; separate recall × distinct hazard/category tags. **Columns:** `recall_id,recall_number,recall_date,month`. Save to `data/processed/clean_data.csv`.

**Output columns:** `dimension,label,distinct_recalls,share_of_recalls,rank`. Save to `outputs/summary.csv`.

**Worked example — not source data:** A recall with electrical and fire tags counts once overall and once in each relevant tag, so total tag counts may exceed recall count.

Use source documentation for definitions. Do not quietly drop rows: record exclusions and reasons. Avoid putting raw external data into your public repository unless redistribution is permitted.
