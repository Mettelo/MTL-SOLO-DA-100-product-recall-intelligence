# Download and prepare the data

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


## Step by step
1. Open the official link in a browser. If a JSON response displays as text, Ctrl+S (Windows) or Cmd+S (Mac); ensure extension is .json, not .html. If CSV is displayed, save as .csv. For XLSX or ZIP save downloaded file rather than its web preview. Rename to the local filename above where appropriate.
2. If ZIP, extract the stated CSV; if XLSX, open the relevant table and consult notes, not all worksheets. 
3. Put the required input in `data/raw/` and check the file isn't an HTML error page. 
4. From repo root optionally run `python scripts/check_inputs.py`; follow errors. Where manual fallback is used, record the equivalent source and adjust read instructions, rather than claiming the checker passed unchanged.
5. Complete `data/source_manifest.csv` with actual retrieval and source version. Use an immutable copy for analysis; note any revised vintage.
6. If both official routes fail, request the exact data pack from Mettelo and provide project ID and error; do not invent data or use a non-equivalent mirror.



## Mettelo data-pack handoff and mandatory readiness check

When Mettelo has published an approved data pack, use that fixed copy first. Download the exact project files, do not extract unrelated datasets or overwrite the original. Save in local `data/raw/` (unless 095 large original: outside repo). Check file opens, required field names, time/cohort, size and record count. Run `python scripts/check_inputs.py` where available; if using equivalent manual route, document the structural validation in manifest. Inspect five source rows/cells, record their original row/worksheet/ID, values, retrieval date and SHA-256 if possible (Windows PowerShell `Get-FileHash -Algorithm SHA256 <path>`).

If download returns HTML, sign-in page, empty file, missing columns or a wrong period, do not analyse it. Use the exact fallback API/file route above. If still unavailable, send Mettelo the project ID, filename, link, error and attempt. No substitute data without sign-off. Do not upload the original to a public GitHub repository; use approved data portal, share authorised extracts only.
