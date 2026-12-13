#!/usr/bin/env python3
"""Bulk-rename files using a regex, with a dry-run mode."""
import argparse
import os
import re


def main():
    ap = argparse.ArgumentParser(description="Regex bulk rename with dry-run.")
    ap.add_argument("directory")
    ap.add_argument("--pattern", required=True, help="regex to match in the filename")
    ap.add_argument("--replace", required=True, help="replacement (backrefs allowed)")
    ap.add_argument("--ext", default=None, help="only touch this extension, e.g. .jpg")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    regex = re.compile(args.pattern)
    planned = []
    for name in sorted(os.listdir(args.directory)):
        path = os.path.join(args.directory, name)
        if not os.path.isfile(path):
            continue
        if args.ext and not name.lower().endswith(args.ext.lower()):
            continue
        new_name = regex.sub(args.replace, name)
        if new_name != name:
            planned.append((name, new_name))

    if not planned:
        print("nothing to rename")
        return

    for old, new in planned:
        print(f"{old}  ->  {new}")

    if args.dry_run:
        print(f"\n[dry-run] {len(planned)} file(s) would be renamed. Nothing changed.")
        return

    for old, new in planned:
        src = os.path.join(args.directory, old)
        dst = os.path.join(args.directory, new)
        if os.path.exists(dst):
            print(f"skip (target exists): {new}")
            continue
        os.rename(src, dst)
    print(f"\nrenamed {len(planned)} file(s)")


if __name__ == "__main__":
    main()
