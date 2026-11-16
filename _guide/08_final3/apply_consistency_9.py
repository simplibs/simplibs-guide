#!/usr/bin/env python3
"""apply_consistency_9.py - three small fixes of statements that disagree with the rest of the guides.

Run after apply_links_8.py (the new paragraph links to ../tests/).

Each rule: file, text to find, replacement, how many times it must occur.
Nothing is written until every rule fits. A rule already applied is skipped,
so a second run changes nothing. Line endings (LF/CRLF) are kept.

Usage:  python apply_links_8.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [
    # Workflow lives in collaboration/, not in the structure guides
    ("collaboration/README_GUIDE_WORKFLOW.md",
     "Moved to the structure guides because", "Moved to the collaboration guides because", 1),
    # code guide 14.2: which kind of template uses which marker
    ("code/README_GUIDE_CODE.md",
     "They follow the style of the other templates: `<PLACEHOLDER>`, a\n"
     "comment on top that says where to save the file, and \"delete what is not needed\".",
     "Each has a comment on top that says where to save the file and \"delete what is not needed\", and marks\n"
     "the places to fill in with `<PLACEHOLDER>`. The assistant fills them in while writing the code, so nothing of\n"
     "them stays in a finished file. (The README templates mark places the same way; the templates of the tests and\n"
     "of the project files use the tokens `@@NAME@@` and `TODO(simplibs)` instead, see the\n"
     "[structure guide](../structure/README_GUIDE_STRUCTURE.md).)", 1),
    # structure guide: a short word on test_architecture.py
    ("structure/README_GUIDE_STRUCTURE.md",
     "\n`tests/` has no `__init__.py` (the reason is in the tests guide).",
     "\n`test_architecture.py` reads the sources with `ast` and checks the layout of the library: the general part (names, design\n"
     "notes, the mirror of `src/` in `tests/`) is always on, and the layer check is filled in only where the folders are layers.\n"
     "What it checks and how it is written is in the [tests guide](../tests/README_GUIDE_TESTS.md).\n"
     "\n`tests/` has no `__init__.py` (the reason is in the tests guide).", 1),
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
