# Acceptance criteria — Consumer Product Recall Intelligence

## Data readiness (mandatory)
Open every approved input and inspect ≥5 rows/cells; confirm exact schema, period and grain, correct source and reuse terms, source size/hash, download date, row counts and scope. Save evidence in D1. If download fails, use documented equivalent route or obtain Mettelo approval; no made-up rows or alternate dataset. Pending source packs must not be marked ready.

## Scenario-specific validation

| Test | Pass condition | Evidence |
|---|---|---|
| T1 | All base IDs unique, 2025 RecallDate only; log out-of-range and duplicate records, reconcile count to source filtered response. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |
| T2 | Each hazard/category bridge pair unique; Unknown only when no valid tag; bridge ID exists in base; no cross-join multiplication. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |
| T3 | Each tag distinct count ≤ total base count; share=tag/total; monthly distinct totals sum exactly to base, tag shares may sum >100%. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |
| T4 | 12 monthly rows, known hazard priority rank/count and months_present reproducible; unknown coverage count separately; 5 source checks across months/categories. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |
| T5 | Use short coding labels and source evidence only; no consumer contacts, injury statistics, photos or defect-risk rate comparisons. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |

## Sign-off gates
| Gate | Pass condition |
|---|---|
| A1 | D1 actual approved data opened and provenance complete; Q1–Q5 and scope recorded. |
| A2 | D2 same results when rerun from approved inputs; correct grain, filters, missing values and exclusions; no hidden manual steps. |
| A3 | D3 CSV header/order, row coverage and calculations meet [deliverables](DELIVERABLES.md), including `outputs/monthly_recalls.csv`, `outputs/recall_theme_priority.csv`, `data/processed/recall_hazard_bridge.csv`, `data/processed/recall_category_bridge.csv`; report quantitatively answers all Q1–Q5. |
| A4 | All three charts labelled with units, dates, cohort and source; figures trace to summary; T1–T5 executed, five source checks recorded; no unresolved material discrepancy. |
| A5 | D5 follows the decision rule below with evidence, comparator, practical owner/timeframe/KPI and limitations. |
| A6 | D6 repository is the participant's assigned delivery repository under Mettelo, reviewer has access; tag and SHA match, contributions/attribution complete; no prohibited data committed. |

## Decision rule
Rank non-Unknown hazard codes by distinct recall count (tie alphabetical), show share and number of months present. Select up to three supported hazard themes; if missing coding is substantial, recommend an additional data-quality review rather than treating Unknown as a hazard priority. For each give a supplier assurance question, documentation request and monitoring cadence.

Material gate or test failure blocks sign-off. Unknown, unavailable, suppressed or excluded values must be stated; a BLOCKED test is not a pass. No marks for fictional findings.