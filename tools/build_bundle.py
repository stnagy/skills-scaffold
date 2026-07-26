#!/usr/bin/env python3
"""Concatenate every file in this repository into one markdown document.

The provenance header stamps the last commit that touched a SOURCE file --
deliberately not HEAD. Stamping HEAD would make the CI job that commits this
file invalidate its own output on every run and loop forever.
"""
import os, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT  = os.path.join(REPO, "SCAFFOLD-SINGLE-FILE.md")
SELF = "SCAFFOLD-SINGLE-FILE.md"

def git(*a):
    return subprocess.check_output(["git", "-C", REPO, *a]).decode().strip()

# Last commit touching anything other than the generated bundle and the tooling
# that generates it. Requires full history (fetch-depth: 0 in CI).
_spec = [".", f":(exclude){SELF}", ":(exclude)tools/", ":(exclude).github/"]
sha  = git("log", "-1", "--format=%H", "--", *_spec)
date = git("log", "-1", "--format=%cs", "--", *_spec)
if not sha:
    sys.exit("ERROR: no source commit found. Is this a shallow clone? "
             "CI needs actions/checkout with fetch-depth: 0.")

ORDER = [
 ("Start here", [
   "README.md",
   "DISCLAIMER.md",
   "docs/architecture.md",
 ]),
 ("The router", [
   "router/router.md",
 ]),
 ("The shared verification spine", [
   "spine/verification-before-filing.md",
   "spine/quality-rubric.template.md",
   "spine/three-reader-review.md",
   "spine/definition-of-done.template.md",
   "spine/volatile-authorities.template.md",
 ]),
 ("Process and domain skills", [
   "skills/README.md",
   "skills/process/_template.process-skill.md",
   "skills/process/example.brainstorm-a-matter.md",
   "skills/domain/_template.domain-skill.md",
 ]),
 ("Repository meta (trim these if you are short on context)", [
   "CONTRIBUTING.md",
   "LICENSE",
 ]),
]

# Completeness gate. Ordering is editorial, so it cannot be derived from the
# filesystem -- which means a new file would be silently omitted. Fail loudly
# instead: adding a file to the repo requires adding it to ORDER.
EXCLUDE = {SELF, "tools/build_bundle.py", "tools/verify_bundle.py",
           ".github/workflows/bundle.yml"}
listed = [f for _, fs in ORDER for f in fs]
tracked = [f for f in git("ls-files").splitlines() if f not in EXCLUDE]
missing = sorted(f for f in tracked if f not in listed)
stale   = sorted(f for f in listed if f not in tracked)
if missing:
    sys.exit(f"ERROR: tracked but not in ORDER (add it): {missing}")
if stale:
    sys.exit(f"ERROR: in ORDER but not tracked (remove it): {stale}")

RULE = "=" * 78

# The delimiter is an unfenced rule line, chosen so it cannot collide with the
# markdown code fences inside the source files. It can still collide with a
# literal 78-character rule in a source file. Check.
for f in listed:
    with open(os.path.join(REPO, f), encoding="utf-8") as fh:
        for i, line in enumerate(fh, 1):
            if line.rstrip("\n") == RULE:
                sys.exit(f"ERROR: {f}:{i} contains the bundle delimiter. "
                         f"Change that line or change RULE.")

parts = []
parts.append(f"""# IP Skill Suite — Scaffold (single-file bundle)

Every file in the `skills-scaffold` repository, concatenated into one document so you
can hand the whole scaffold to an AI assistant in a single paste or upload. No zip, no
repository browsing, no plugins required.

**Provenance.** Generated from `github.com/stnagy/skills-scaffold` at commit
`{sha[:12]}` ({date}). The repository is canonical; this file is a dated snapshot.
If the two disagree, the repository wins. Re-download before relying on anything here.

**This is not legal advice and does not create an attorney-client relationship.** See
the DISCLAIMER section below. Every legal authority referenced by any skill must be
verified against a primary source, live, before you rely on it.

## How to use this

1. Paste or upload this file into Claude, ChatGPT, or another assistant, together with
   the essay it accompanies.
2. Describe your role, your practice area, and the tasks you actually repeat.
3. Ask the assistant to **interview you** before it writes anything. That one
   instruction produces markedly better skills than asking it to generate a suite cold.
4. Ask it to draft your router first, then one domain skill, then wire both to the
   verification gate.

If you would rather start small, skip to `spine/verification-before-filing.md` below and
build only that. It is the highest-return single piece.

## What is in here

A note on cross-references: files in the repository link to each other by relative path
(for example `../../spine/quality-rubric.template.md`). Those paths are preserved
verbatim below. In this bundle they refer to the correspondingly named sections.
""")

n = 0
for section, files in ORDER:
    parts.append(f"\n### {section}\n")
    for f in files:
        n += 1
        parts.append(f"{n:>3}. `{f}`")
parts.append(f"\n{n} files total.\n")

for section, files in ORDER:
    parts.append(f"\n\n{RULE}\n==  SECTION: {section}\n{RULE}\n")
    for f in files:
        body = open(os.path.join(REPO, f), encoding="utf-8").read().rstrip("\n")
        parts.append(f"\n\n{RULE}\n==  FILE: {f}\n{RULE}\n\n{body}\n")

parts.append(f"\n\n{RULE}\n==  END OF BUNDLE — {n} files from commit {sha[:12]} ({date})\n{RULE}\n")

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(parts))
print(f"wrote {OUT}: {os.path.getsize(OUT)} bytes, {n} files, source commit {sha[:12]} ({date})")
