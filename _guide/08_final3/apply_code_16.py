#!/usr/bin/env python3
"""apply_code_16.py - guide of code, the rest of the tone pass and of the checklists (sixth piece of step 6).

Three numbers from the snapshot of seven libraries are left out; five sentences are softened (`must not` ->
`should not`, `never twice` -> `not twice`, ...); the checklists of chapters 9, 11, 12, 13 and 14 read
"look at whether"; 14.1 mentions the `# Annotations` anchor. The words in code examples, in docstrings
inside the examples and in factual statements stay as they are.

Independent of the other scripts. Usage:  python apply_code_16.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('code/README_GUIDE_CODE.md', 'The numbers show the same thing: in the seven libraries, of 470 files that use numbering, 392 stay on one\nlevel, 74 reach two, and only 4 reach three.', 'In practice most numbered functions stay on one level, a few reach two, and three is rare.', 1),
    ('code/README_GUIDE_CODE.md', '`ParamError` is by far the most common, about three of four raise\nsites in the libraries.', '`ParamError` is by far the most common.', 1),
    ('code/sections/section_code_validation_exceptions.md', '`ParamError` is by far the most used: about three of four `raise …Error(` sites in the seven libraries.', '`ParamError` is by far the most used.', 1),
    ('code/README_GUIDE_CODE.md', 'and it must not push the code away.', 'and it should not push the code away.', 1),
    ('code/README_GUIDE_CODE.md', '*Why:* validate once, at the entrance, and never twice.', '*Why:* validate once, at the entrance, and not twice.', 1),
    ('code/sections/section_code_classes.md', 'validate once at the entrance, never twice (7.3).', 'validate once at the entrance, not twice (7.3).', 1),
    ('code/README_GUIDE_CODE.md', 'the name is the first documentation and the only one that is always read.', 'the name is the first documentation and the one that is read most often.', 1),
    ('code/README_GUIDE_CODE.md', '* **A full list of changes**, and never a bundle of the whole project: only the files that changed.', '* **A full list of changes**, and not a bundle of the whole project: by default only the files that changed.', 1),
    ('code/README_GUIDE_CODE.md', '### 9.5 Checklist\n\n', '### 9.5 Checklist\n\nLook at whether:\n\n', 1),
    ('code/README_GUIDE_CODE.md', '### 11.5 Checklist\n\n', '### 11.5 Checklist\n\nLook at whether:\n\n', 1),
    ('code/README_GUIDE_CODE.md', '### 12.5 Checklist\n\n', '### 12.5 Checklist\n\nLook at whether:\n\n', 1),
    ('code/README_GUIDE_CODE.md', '### 13.5 Checklist\n\n', '### 13.5 Checklist\n\nLook at whether:\n\n', 1),
    ('code/README_GUIDE_CODE.md', '### 14.1 Before code is handed in\n\n**Structure**', '### 14.1 Before code is handed in\n\nLook at whether:\n\n**Structure**', 1),
    ('code/README_GUIDE_CODE.md', '* [ ] Imports are one block; `# Outers` has more than one dot, `# Inners` exactly one.', '* [ ] Imports are one block; `# Outers` has more than one dot, `# Inners` exactly one; what exists only for type analysis stands under `# Annotations`.', 1)]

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
