# Analysis specification — Consumer Product Recall Intelligence

## Decision
Rank non-Unknown hazard codes by distinct recall count (tie alphabetical), show share and number of months present. Select up to three supported hazard themes; if missing coding is substantial, recommend an additional data-quality review rather than treating Unknown as a hazard priority. For each give a supplier assurance question, documentation request and monitoring cadence.

## Walkthrough
1. Download JSON response and expand only RecallID, RecallNumber, RecallDate and separate arrays. Excel Power Query: create base query of IDs/dates; create reference queries for Hazards and Products separately, expand only one array per query.
2. Use project/HAZARD_CODING_GUIDE.md to build categorical mapping. Keep a record of rule and review flag; do not use full prose as chart category. Assign Unknown when no supported label.
3. De-duplicate pair keys, group distinct IDs by code; calculate shares against base count. Create month table with all 12 months, left join counts only after confirming complete response.

**Illustrative calculation (fictional):** A recall with electrical and fire tags counts once overall and once in each relevant tag, so total tag counts may exceed recall count.

## Output contract
| ID | Required files | Specific acceptance evidence |
|---|---|---|
| D1 | `docs/01-discovery/requirements.md`, `data/metadata/SOURCE_MANIFEST.md`, `data/source_manifest.csv` | Stakeholder, decision, Q1–Q5, scope/field mapping; filenames, source/version, retrieval date, size/hash, row counts, five source checks and licence/portal access. |
| D2 | Editable `analysis/analysis.xlsx`, `analysis/analysis.ipynb` or `analysis/analysis.sql`; `data/processed/clean_data.csv`; `docs/02-implementation/method_log.md` | Reproducible from approved source, grain one recall ID for total; separate recall × distinct hazard/category tags; all filters/formulas/exclusion logic documented. |
| D3 | `outputs/summary.csv`, `outputs/monthly_recalls.csv`, `outputs/recall_theme_priority.csv`, `data/processed/recall_hazard_bridge.csv`, `data/processed/recall_category_bridge.csv`, `outputs/data_quality.csv`, `outputs/quality_log.csv`, `outputs/report.pdf` or `outputs/report.md` | Exactly specified headers/rows and all five questions answered quantitatively. Three required visuals (below) and source/period/units/denominators labelled. |
| D4 | `docs/03-validation/test_results.csv`, `docs/03-validation/source_spot_checks.csv` | T1–T5 expected, actual, evidence, pass/fail/blocked and disposition; ≥5 independent checks, no unresolved material issue. |
| D5 | `docs/04-handover/recommendation.md` | Apply stated prioritisation rule; actual value, comparator, linked evidence, owner, next step, due date or timeframe, follow-up metric and limitation for each proposed review. |
| D6 | `submission/FINAL_SUBMISSION.md`, `CONTRIBUTIONS.md` | Assigned delivery repository under Mettelo, exact final commit SHA/tag, artifact links, source/AI disclosure and repeatability instructions. |

### Exact CSV outputs

| Path | Columns in order | Grain/required coverage |
|---|---|---|
| `data/processed/clean_data.csv` | `recall_id,recall_number,recall_date,month` | one recall ID for total; separate recall × distinct hazard/category tags |
| `outputs/summary.csv` | `dimension,label,distinct_recalls,share_of_recalls,rank` | one row per hazard/category code, dimension identifies hazard or product; Unknown explicit |
| `outputs/monthly_recalls.csv` | `month,distinct_recalls,unknown_hazard_recalls,unknown_category_recalls` | 12 rows, Jan–Dec (zero counts only when complete source confirms no notices). |
| `outputs/recall_theme_priority.csv` | `hazard_code,distinct_recalls,share_of_recalls,months_present,review_rank,evidence_request` | Up to three known themes; no casualty or risk estimate. |
| `data/processed/recall_hazard_bridge.csv` | `recall_id,hazard_code,rule,evidence_url,review_flag` | One row per distinct recall/hazard code. |
| `data/processed/recall_category_bridge.csv` | `recall_id,category,rule,evidence_url,review_flag` | One row per distinct recall/category. |
| `outputs/data_quality.csv` | `check_id,input_count,retained_count,excluded_count,missing_count,reason,unit` | One row per meaningful filter or quality check; don't add overlapping counts. |
| `outputs/quality_log.csv` | `check_id,issue,affected_rows,action,evidence` | One row per material issue or empty header if none. |
| `docs/03-validation/source_spot_checks.csv` | `check_id,source_file,source_locator,metric,expected,actual,status,evidence` | At least five independent checks. |

Use blank CSV cells for not available, not zero. Record units: percentages as proportions unless header says pct/pp; `*_pp` is percentage-point number, `*_pct` is percentage number. Do not round before calculation; display in suitable units, with rounding noted.

### Decision pack
- One-page decision summary, followed by methods, data quality and limitations (2–4 pages total or equivalent Markdown).
- Chart 1: Unique monthly recall notices across 2025.
- Chart 2: Known hazard codes ranked by distinct recall count, Unknown separate.
- Chart 3: Product category count and missing-coding coverage.
- Each conclusion links to a relevant table/chart and numerical result, with scope/denominator.
- Provide editable source, not screenshot-only. Supporting tables must be exports of the analysis or traceable calculations.

## Questions
Q1. How many unique notices were published per month in 2025?

Q2. Which coded hazard themes have largest distinct notice counts?

Q3. Which broad product categories appear most frequently?

Q4. How many notices have missing/unknown hazard or product category coding?

Q5. Which three themes warrant supplier assurance review, and what evidence should be requested?

## Validation
See [acceptance criteria](ACCEPTANCE_CRITERIA.md).