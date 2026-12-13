#!/usr/bin/env python3
"""Flatten nested JSON into a flat CSV. Lists become index keys, nested dicts use dot paths."""
import argparse
import csv
import json


def flatten(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            out.update(flatten(v, key))
    elif isinstance(obj, list):
        if all(not isinstance(v, (dict, list)) for v in obj):
            out[prefix] = "|".join(str(v) for v in obj)
        else:
            for i, v in enumerate(obj):
                out.update(flatten(v, f"{prefix}.{i}"))
    else:
        out[prefix] = obj
    return out


def main():
    ap = argparse.ArgumentParser(description="Flatten nested JSON to CSV.")
    ap.add_argument("input")
    ap.add_argument("-o", "--output", default="flat.csv")
    args = ap.parse_args()

    with open(args.input, encoding="utf-8-sig") as f:
        data = json.load(f)
    items = data if isinstance(data, list) else [data]

    rows = [flatten(item) for item in items]
    fields = []
    for r in rows:
        for k in r:
            if k not in fields:
                fields.append(k)

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"records: {len(rows)}")
    print(f"columns: {len(fields)}")
    print(f"written: {args.output}")


if __name__ == "__main__":
    main()
