#!/usr/bin/env python3
"""apply_tone_10.py - softens five rule sentences in the structure and release guides
(round 1 of the tone pass; the facts "PyPI never takes a file back" etc. stay as they are).

Independent of apply_links_8.py and apply_consistency_9.py; run it in any order.

Each rule: file, text to find, replacement, how many times it must occur.
Nothing is written until every rule fits. A rule already applied is skipped,
so a second run changes nothing. Line endings (LF/CRLF) are kept.

Usage:  python apply_links_8.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [
    ("structure/README_GUIDE_STRUCTURE.md",
     "**`TODO(simplibs)` must be gone before a release** and",
     "**`TODO(simplibs)` is meant to be gone before a release** (while a file is being filled in it may stand) and", 1),
    ("structure/README_GUIDE_STRUCTURE.md",
     "(`>=`, never `<`). *Why:* an upper bound would stop an installation the day a dependency is released again, "
     "and the libraries of one family are meant to be installed together in their latest versions.",
     "(`>=`, usually not `<`). *Why:* an upper bound would stop an installation the day a dependency is released again, "
     "and the libraries of one family are meant to be installed together in their latest versions. "
     "*When not:* a dependency known to break with a newer major version may get an upper bound, "
     "with a comment that says why and a line in the CHANGELOG.", 1),
    ("structure/README_GUIDE_STRUCTURE.md",
     "**A guidance comment is always `<!-- TODO(simplibs): … -->`.**",
     "**A guidance comment is written as `<!-- TODO(simplibs): … -->`.**", 1),
    ("structure/README_GUIDE_STRUCTURE.md",
     "*Related libraries* may list more, but never fewer |",
     "*Related libraries* may list more, but should not list fewer |", 1),
    ("structure/README_GUIDE_RELEASE.md",
     "The name in it must be **the name of this library**;",
     "The name in it should be **the name of this library**;", 1),
]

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
