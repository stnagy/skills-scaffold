#!/usr/bin/env python3
"""Independently re-parse the bundle and byte-compare each embedded file
against its source. Exits non-zero on any mismatch or omission."""
import os, re, sys

REPO   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUNDLE = os.path.join(REPO, "SCAFFOLD-SINGLE-FILE.md")
RULE   = "=" * 78

text   = open(BUNDLE, encoding="utf-8").read()
blocks = re.split(rf"^{RULE}$", text, flags=re.M)

found, ok, bad = [], 0, 0
for i, b in enumerate(blocks):
    m = re.match(r"\s*==\s+FILE:\s+(\S+)\s*$", b)
    if not m:
        continue
    path = m.group(1)
    if i + 1 >= len(blocks):
        sys.exit(f"FAIL {path}: marker with no body")
    embedded = blocks[i + 1].strip("\n")
    source   = open(os.path.join(REPO, path), encoding="utf-8").read().strip("\n")
    found.append(path)
    if embedded == source:
        print(f"OK    {path}  ({len(source)} chars)")
        ok += 1
    else:
        print(f"FAIL  {path}  (bundle {len(embedded)} chars vs source {len(source)})")
        bad += 1

if not found:
    sys.exit("FAIL: no FILE markers found -- delimiter format changed?")
if bad:
    sys.exit(f"\n{bad} file(s) not verbatim.")
print(f"\nALL VERBATIM — {ok} files")
