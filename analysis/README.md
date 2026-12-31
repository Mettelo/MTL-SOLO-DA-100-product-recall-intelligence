# Analysis workspace

Create analysis.xlsx, analysis.ipynb or analysis.sql here; include instructions to reproduce all outputs. Follow [local build guide](../project/LOCAL_BUILD_GUIDE.md).

1. Parse JSON response; filter exactly 2025 by RecallDate, validate distinct RecallID; keep dates and factual categories only.
2. Create distinct recall-hazard and recall-product-category bridge rows using the [hazard coding guide](../project/HAZARD_CODING_GUIDE.md); map blank to Unknown; avoid exploding both arrays into a cross join.
3. Count distinct recalls monthly, by hazard and product category; calculate share = distinct tagged recalls/total unique recalls; multi-tag shares may exceed 100% when summed.
4. Identify persistent and concentrated hazard themes; use source recall detail for five verification samples, not images or injury narratives.
5. Recommend three supplier review themes, owner and monitoring metric, recognising no denominator for product risk.
