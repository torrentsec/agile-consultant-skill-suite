#!/usr/bin/env python3
"""Fail if any file listed in docs/provenance.md no longer exists.

docs/provenance.md maps every file from the original project and the first agile
suite to where it lives now. This check stops content being lost by accident.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = re.findall(r"^\| `[^`]+` \| `([^`]+)` \|$", (ROOT / "docs/provenance.md").read_text(), re.M)
missing = [p for p in rows if not (ROOT / p).exists()]
if len(rows) < 158:
    sys.exit(f"docs/provenance.md lists only {len(rows)} files; expected at least 158")
if missing:
    sys.exit("Files from the provenance map are missing:\n  " + "\n  ".join(missing))
print(f"All {len(rows)} files in the provenance map exist.")
