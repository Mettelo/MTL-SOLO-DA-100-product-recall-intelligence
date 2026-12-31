# Deliverables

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


Report length: 2–4 pages (or equivalent Markdown), with decision summary, methods, visuals and limitations. Include three readable charts with titles, units, period, denominators and attribution. Tables may supplement visuals. Each recommendation must identify a named role, a realistic timescale and the evidence that supports it.
