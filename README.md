# Quick Python Tools

Small, dependency-free Python utilities for everyday data chores. Every script uses the
standard library only, so it runs anywhere with Python 3.9+.

| Script | What it does |
|---|---|
| `csv_clean.py` | Clean a messy CSV: trim whitespace, dedupe rows, drop empty columns, normalize headers |
| `json_flatten.py` | Flatten nested JSON into a flat CSV (handles lists, nested objects) |
| `html_table_to_csv.py` | Extract every `<table>` from an HTML file/page into CSV files |
| `batch_rename.py` | Bulk-rename files with a regex, with a dry-run preview |

## Usage

```bash
# Clean a CSV (writes cleaned.csv, prints a summary)
python csv_clean.py messy.csv -o cleaned.csv

# Flatten nested JSON to CSV
python json_flatten.py input.json -o flat.csv

# Pull tables out of a saved HTML page
python html_table_to_csv.py page.html -d out_tables/

# Preview a rename, then apply it
python batch_rename.py ./photos --pattern "IMG_(\d+)" --replace "photo_\1" --dry-run
python batch_rename.py ./photos --pattern "IMG_(\d+)" --replace "photo_\1"
```

## Design notes

- No third-party dependencies, no telemetry, no network calls.
- Every script is safe by default: `batch_rename.py` requires `--dry-run` output to be
  reviewed first, the other scripts write to a new file unless you pass `--in-place`.
- Written to be read: each file is under ~120 lines.

## Example: cleaning a real CSV

Input:

```csv
 Name , EMAIL ,,notes
 Alice , a@example.com ,,
 Bob , b@example.com ,,call back
 Alice , a@example.com ,,
```

`python csv_clean.py messy.csv` →

```csv
name,email,notes
Alice,a@example.com,
Bob,b@example.com,call back
```

(dropped the empty column, trimmed spaces, lowercased headers, removed the duplicate row)

## Contact

Available for small paid fixes and automation work. Open an issue on this repo if you
want a variation of any script.
