#!/usr/bin/env python3
"""Fail if any file listed in docs/provenance.md no longer exists.

docs/provenance.md maps every file from the original project and the first agile
suite to where it lives now. This check stops content being lost by accident.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Exact number of mapped original files. Change it only when you deliberately add
# a new row to docs/provenance.md; removing a row must fail.
EXPECTED_ROWS = 162

rows = re.findall(r"^\| `([^`]+)` \| `([^`]+)` \|$", (ROOT / "docs/provenance.md").read_text(), re.M)
originals = [o for o, _ in rows]
errors = []
if len(rows) != EXPECTED_ROWS:
    errors.append(f"docs/provenance.md maps {len(rows)} files; expected exactly {EXPECTED_ROWS}")
dupes = sorted({o for o in originals if originals.count(o) > 1})
if dupes:
    errors.append("duplicate original files in the map: " + ", ".join(dupes))
def present(path):
    # Entries ending in "/" are folders; every other entry must be a regular file.
    return (ROOT / path).is_dir() if path.endswith("/") else (ROOT / path).is_file()


missing = [p for _, p in rows if not present(p)]
if missing:
    errors.append("files from the provenance map are missing:\n  " + "\n  ".join(missing))
if errors:
    sys.exit("\n".join(errors))
print(f"All {len(rows)} files in the provenance map exist.")
