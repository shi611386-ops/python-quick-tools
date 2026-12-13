#!/usr/bin/env python3
"""Extract every <table> from an HTML file into separate CSV files."""
import argparse
import csv
import os
import re
from html.parser import HTMLParser


class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables = []
        self._row = None
        self._cell = None
        self._depth = 0

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self._depth += 1
            if self._depth == 1:
                self.tables.append([])
        elif tag == "tr" and self._depth == 1:
            self._row = []
        elif tag in ("td", "th") and self._depth == 1:
            self._cell = []

    def handle_endtag(self, tag):
        if tag == "table":
            self._depth -= 1
        elif tag == "tr" and self._depth == 1 and self._row is not None:
            if self._row:
                self.tables[-1].append(self._row)
            self._row = None
        elif tag in ("td", "th") and self._depth == 1 and self._cell is not None:
            text = re.sub(r"\s+", " ", "".join(self._cell)).strip()
            if self._row is not None:
                self._row.append(text)
            self._cell = None

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)


def main():
    ap = argparse.ArgumentParser(description="Extract HTML tables to CSV files.")
    ap.add_argument("input")
    ap.add_argument("-d", "--outdir", default="tables")
    args = ap.parse_args()

    with open(args.input, encoding="utf-8", errors="replace") as f:
        html = f.read()

    p = TableParser()
    p.feed(html)

    os.makedirs(args.outdir, exist_ok=True)
    count = 0
    for i, table in enumerate(p.tables, 1):
        if not table:
            continue
        path = os.path.join(args.outdir, f"table_{i}.csv")
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(table)
        count += 1
        print(f"table {i}: {len(table)} rows -> {path}")
    print(f"total tables written: {count}")


if __name__ == "__main__":
    main()
