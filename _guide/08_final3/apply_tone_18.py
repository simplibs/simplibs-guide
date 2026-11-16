#!/usr/bin/env python3
"""apply_tone_18.py - tone pass 2: Workflow, main README guide, helper README guide (six sentences).

`never` / `must` in sentences that are advice, not facts, become "not" / "should" / "as a rule";
the facts (a marker is always a marker, a test must be able to fail, a reader must know ...) stay.

Independent of the other scripts. Usage:  python apply_tone_18.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('collaboration/README_GUIDE_WORKFLOW.md', '* **Changes never rewrite a file.** A rewritten file', '* **A change does not rewrite a file, as a rule** (a deliberate exception is named below). A rewritten file', 1),
    ('collaboration/README_GUIDE_WORKFLOW.md', '* **The answer is a patch**, never a rewritten batch.', '* **The answer is a patch**, not a rewritten batch.', 1),
    ('readme/README_GUIDE_MAIN_README.md', '`check_docs.py` must report nothing afterwards.', '`check_docs.py` should report nothing afterwards.', 1),
    ('readme/README_GUIDE_MAIN_README.md', 'It must run as it stands.', 'It should run as it stands.', 1),
    ('readme/README_GUIDE_MAIN_README.md', 'may have fewer levels — never pad to reach four.', 'may have fewer levels — do not pad to reach four.', 1),
    ('readme/README_GUIDE_HELPER_READMES.md', '**never pseudocode**', '**not pseudocode**', 1)]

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
