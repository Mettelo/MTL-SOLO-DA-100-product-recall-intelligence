# Source register

## Exact input files

| Local filename | Official source |
|---|---|
| `cpsc_recalls_2025.json` | [Save file / open](https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=2025-01-01&RecallDateEnd=2025-12-31) |

**Publisher page:** [Source and documentation](https://www.cpsc.gov/Recalls/CPSC-Recalls-Application-Program-Interface-API-Information)

**Fallback:** [Publisher or documented alternative](https://catalog.data.gov/dataset/cpsc-recalls-data-service)

**Expected size/scope:** One year of JSON notices; small relative to full historical feed.

Click API URL; save response as cpsc_recalls_2025.json; use browser Save As or downloaded file. If API is unavailable, use CPSC API information from data.gov and retry with date filters; search https://www.cpsc.gov/Recalls by date to manually validate records, not substitute a partial sample without approval.

**Required data fields:** RecallID, RecallNumber, RecallDate, Products[].Type/CategoryID or Name if needed, Hazards[].Name (or hazard descriptor per guide), Remedies[].Name; keep only necessary factual labels.

**Licence and attribution:** US CPSC public federal factual recall data (data.gov public-domain listing); cite CPSC, dates and RecallID; avoid third-party photos, text reproduction and trademarks.

**Data readiness (31 December 2026):** SOURCE ROUTE IDENTIFIED — official JSON response was observed; full original payload has not been saved or imported in this workspace. Before participant release, Mettelo should validate the download/import and optionally upload a fixed source pack.


Publisher source page checked 31 December 2026. Direct URLs are published links or documented API queries; file payload/availability must still be smoke-tested by owner. No representation of full binary verification is made. Fallback is for the same source/cohort, not interchangeable data.


For browser previews or API responses, follow the [download and save-to-file instructions](DOWNLOAD_GUIDE.md).