# Download and prepare the data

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

**Data availability (31 December 2026):** SOURCE ROUTE IDENTIFIED — official JSON response was observed; full original payload has not been saved or imported in this workspace. Mettelo's actual-file validation remains pending; request the approved pack if access fails.

## Access and use

Open the date-filtered CPSC recall API response and save the JSON as `cpsc_recalls_2025.json`. Required fields: RecallID, RecallNumber, RecallDate, product type/category or short name as needed, and hazard names or descriptors. Use the [hazard coding guide](../project/HAZARD_CODING_GUIDE.md) for consistent factual labels. If API access fails, use the official API documentation and the same date filter or request the Mettelo pack; do not substitute a partial sample.

If Mettelo publishes an approved pack, use that fixed version. If the official route fails and no pack is available, report the project ID, filename and error before beginning. Do not use an unrelated dataset.

Open the file to confirm it contains the expected fields and scope rather than an error page. Record source/version, retrieval date, relevant field mapping and limitations in the analysis or accompanying documentation. Preserve original inputs; do not commit sensitive or restricted files. Use any suitable tool.

## Save the exact files on Windows

These official API endpoints return data, not a download page; the publisher controls whether the browser displays or saves it. Right-click the link and choose **Save link as…**, keeping its specified extension. Do not save a rendered HTML page or a sign-in/error response. If that fails, open Windows PowerShell in the desired local folder and paste the commands below. These use Windows curl.exe to save the publisher's response to the exact filename; no external data is uploaded. 

```powershell
curl.exe --fail --location --user-agent 'MetteloDatasetDownload/1.0' --output 'cpsc_recalls_2025.json' 'https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=2025-01-01&RecallDateEnd=2025-12-31'
```

Check that each command succeeded, open the file and verify the required fields and scope. If the publisher rejects the request, follow the official fallback or request the Mettelo approved data pack. Do not repeatedly retry blocked access. Actual file import remains pending validation.
