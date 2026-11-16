#!/usr/bin/env python3
"""apply_status_20.py - the last cleanup of the headers (step 9).

"round N" is history and goes: the guides that are still tested on new libraries say "in use", the hub
explains the two states (settled, in use). Two sentences of the structure guide that said the release guide
was still to be written now point to it. The code guide has one emoji for "written" like the others.

Run it AFTER apply_hub_19.py and the batch hub_batch_02.txt (it edits README_GUIDE.md).
Usage:  python apply_status_20.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('structure/README_GUIDE_RELEASE.md', 'Status: 🟡 **round 1**. Written from', 'Status: 🟡 **in use**. Written from', 1),
    ('structure/README_GUIDE_STRUCTURE.md', 'Status: 🟡 **round 4**: all nine chapters are written; the tools and the release guide follow. Written from', 'Status: 🟡 **in use**: all nine chapters are written; the tools follow. Written from', 1),
    ('structure/README_GUIDE_STRUCTURE.md', '🟡 The steps of the upload itself belong to the release guide, which is still to be written.', 'The steps of the upload itself are in the [release guide](README_GUIDE_RELEASE.md).', 1),
    ('tests/sections/section_testing_tools.md', 'Status: 🟡 **round 4**.', 'Status: 🟡 **in use**.', 1),
    ('tests/sections/section_testing_recipes.md', 'Status: 🟡 **round 5**.', 'Status: 🟡 **in use**.', 1),
    ('tests/sections/section_testing_setup.md', 'Status: 🟡 **round 5**.', 'Status: 🟡 **in use**.', 1),
    ('tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md', 'Status: ✅ written in round 2 and settled.', 'Status: ✅ settled.', 1),
    ('collaboration/README_GUIDE_WORKFLOW.md', 'Status: 🟡 **round 6**. Moved to the collaboration guides because', 'Status: 🟡 **in use**. It is among the collaboration guides because', 1),
    ('collaboration/README_GUIDE_COLLABORATION.md', 'Status: 🟡 **round 1**.', 'Status: 🟡 **in use**.', 1),
    ('README_GUIDE.md', 'Status: 🟡 **round 1**. The entrance to the guides; the details are in the guides themselves.', 'Status: 🟡 **in use**. The entrance to the guides; the details are in the guides themselves. The status at the top of a guide is ✅ settled or 🟡 in use (tested on new libraries, small additions expected).', 1),
    ('code/README_GUIDE_CODE.md', "Status: 🟢 all chapters written. The Open questions at the end wait for the author's decision.", 'Status: ✅ all chapters written. The Open questions at the end are for the audit before 1.0.0 and for later rounds.', 1)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="docs" if Path("docs").is_dir() else ".")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    root = Path(a.root)
    texts, crlf, problems, plan = {}, {}, [], []
    for f, old, new, cnt in RULES:
        p = root / f
        if not p.is_file():
            problems.append(f"missing file: {f}"); continue
        if f not in texts:
            raw = p.read_bytes().decode("utf-8")
            crlf[f] = "\r\n" in raw
            texts[f] = raw.replace("\r\n", "\n")
        t = texts[f]; n = t.count(old)
        if n == 0:
            if new in t: plan.append(f"skip (already done): {f}: {old[:50]!r}")
            else: problems.append(f"not found: {f}: {old[:70]!r}")
            continue
        if old in new and new in t:  # the new text contains the old one: already applied
            plan.append(f"skip (already done): {f}: {old[:50]!r}"); continue
        if cnt is not None and n != cnt:
            problems.append(f"{f}: expected {cnt}x, found {n}x: {old[:60]}"); continue
        texts[f] = t.replace(old, new); plan.append(f"{n}x {f}: {old[:45]} -> {new[:45]}")
    print("\n".join(plan))
    if problems:
        print("\nNOTHING WRITTEN, problems:"); print("\n".join(problems)); return 1
    if a.dry_run: print("\n--dry-run: nothing written"); return 0
    for f, t in texts.items():
        p = root / f
        out = t.replace("\n", "\r\n") if crlf[f] else t
        if p.read_bytes().decode("utf-8") != out: p.write_bytes(out.encode("utf-8"))
    print("\ndone"); return 0

if __name__ == "__main__": sys.exit(main())
