#!/usr/bin/env python3
"""Clean a messy CSV: trim cells, normalize headers, drop empty columns, dedupe rows."""
import argparse
import csv
import sys


def clean_rows(rows):
    headers = [(h or "").strip().lower().replace(" ", "_") for h in rows[0]]
    body = [[(c or "").strip() for c in r] for r in rows[1:]]

    # drop columns that are empty in every row
    keep = [i for i in range(len(headers)) if any(r[i] for r in body)]
    headers = [headers[i] for i in keep]
    body = [[r[i] for i in keep] for r in body]

    # dedupe while keeping first occurrence order
    seen = set()
    unique = []
    for r in body:
        key = tuple(r)
        if key not in seen:
            seen.add(key)
            unique.append(r)
    return headers, unique


def main():
    ap = argparse.ArgumentParser(description="Clean a messy CSV file.")
    ap.add_argument("input")
    ap.add_argument("-o", "--output", help="output path (default: cleaned.csv)")
    ap.add_argument("--in-place", action="store_true")
    args = ap.parse_args()

    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        sys.exit("empty file")

    headers, body = clean_rows(rows)
    out = args.input if args.in_place else (args.output or "cleaned.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(body)

    print(f"rows: {len(rows) - 1} -> {len(body)}")
    print(f"columns kept: {len(headers)}")
    print(f"written: {out}")


if __name__ == "__main__":
    main()
