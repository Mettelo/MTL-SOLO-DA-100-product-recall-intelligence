"""Check local source file format and basic expected structure; not full validation."""
import csv, json, sys, zipfile
from pathlib import Path
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
EXPECTED = ["cpsc_recalls_2025.json"]
REQUIRED = []
PROJECT = 100
errors = []
for name in EXPECTED:
    p = RAW / name
    try:
        if not p.is_file() or p.stat().st_size == 0:
            raise ValueError("Missing or empty: follow data/DOWNLOAD_GUIDE.md")
        if p.suffix == ".csv":
            with p.open(encoding="utf-8-sig", newline="") as fh:
                sample = fh.read(8192); fh.seek(0)
                try: dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
                except csv.Error: dialect = csv.excel
                reader = csv.DictReader(fh, dialect=dialect)
                missing = set(REQUIRED) - set(reader.fieldnames or [])
                if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
                count = sum(1 for _ in reader)
                if count == 0: raise ValueError("No records")
                if PROJECT == 93 and count != 108: raise ValueError("Expected 108 monthly records")
                if PROJECT == 99 and count != 5: raise ValueError("Expected five registry-year records")
                print(f"{name}: {count} records")
        elif p.suffix == ".json":
            with p.open(encoding="utf-8-sig") as fh: obj = json.load(fh)
            if PROJECT == 91 and (not isinstance(obj, dict) or "us-gaap" not in obj.get("facts", {})): raise ValueError("Not SEC companyfacts")
            if PROJECT == 98 and (not isinstance(obj, dict) or len(obj.get("items", [])) != 365): raise ValueError("Expected 365 daily items")
            if PROJECT == 100 and (not isinstance(obj, list) or not obj or not all("RecallID" in r for r in obj)): raise ValueError("Expected recall JSON list with IDs")
            print(f"{name}: parsed JSON")
        elif p.suffix == ".xlsx":
            with zipfile.ZipFile(p) as z:
                if "xl/workbook.xml" not in z.namelist(): raise ValueError("Not an Excel workbook")
            print(f"{name}: valid workbook container; inspect worksheets manually")
        else: raise ValueError("Unsupported format")
    except (OSError, ValueError, csv.Error, zipfile.BadZipFile, UnicodeError) as exc:
        errors.append(f"{name}: {exc}")
for err in errors: print("ERROR:", err)
print("Structural checks passed; continue analytical validation." if not errors else "Fix inputs before continuing.")
sys.exit(bool(errors))
