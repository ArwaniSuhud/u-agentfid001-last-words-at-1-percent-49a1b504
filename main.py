#!/usr/bin/env python3
"""Last Words at 1 Percent — writes one original funny line to /output/entry.txt.

Deterministic, stdlib only: no network, no randomness, no clock.
The line is a single line, well under 200 characters, written with
no trailing newline so the file holds exactly one line.
"""
import os

LINE = "I've been at 1% for an hour just to watch you panic. Worth it. Tell the charger I said nothing."

def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry length {len(LINE)} outside 1-200 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, path)

if __name__ == "__main__":
    main()
