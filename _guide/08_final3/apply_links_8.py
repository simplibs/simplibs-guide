#!/usr/bin/env python3
"""apply_links_8.py - fixes links in docs/ that point to old folders or old file names.

Each rule: file, text to find, replacement, how many times it must occur.
Nothing is written until every rule fits. A rule already applied is skipped,
so a second run changes nothing. Line endings (LF/CRLF) are kept.

Usage:  python apply_links_8.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

S = "structure/README_GUIDE_STRUCTURE.md"
SEC = "code/sections/section_code_{}.md"
MR = "readme/README_GUIDE_MAIN_README.md"
HR = "readme/README_GUIDE_HELPER_READMES.md"

# (file, old, new, count)  count=None: replace every occurrence (at least one)
RULES = [
    # structure guide: old folder names
    (S, "](../code_guides/", "](../code/", 5),
    (S, "](../tests_guides/README_GUIDE_TESTS.md)", "](../tests/README_GUIDE_TESTS.md)", 4),
    (S, "](../tests_guides/section_testing_setup.md#", "](../tests/sections/section_testing_setup.md#", 4),
    (S, "](../readme_guides/helper_readmes/README_GUIDE_HELPER_READMES.md)", "](../readme/README_GUIDE_HELPER_READMES.md)", 3),
    # versioned names left from renaming
    ("tests/README_GUIDE_TESTS.md", "README_GUIDE_WORKFLOW_1.md", "README_GUIDE_WORKFLOW.md", None),
    (SEC.format("classes"), "README_GUIDE_CODE_3.md", "../README_GUIDE_CODE.md", None),
    (SEC.format("validation_exceptions"), "README_GUIDE_CODE_3.md", "../README_GUIDE_CODE.md", None),
    (SEC.format("design_notes"), "README_GUIDE_CODE_3.md", "../README_GUIDE_CODE.md", None),
    (HR, "README_GUIDE_MAIN_README_1.md", "README_GUIDE_MAIN_README.md", None),
    # wrong relative paths
    ("tests/sections/section_testing_setup.md", "](README_GUIDE_MAIN_README.md)", "](../../readme/README_GUIDE_MAIN_README.md)", 1),
    (HR, "](../examples/)", "](examples/)", 1),
    # code guide: the sibling guides (README_GUIDE_PROJECT is replaced by structure + release)
    ("code/README_GUIDE_CODE.md",
     "[README_GUIDE_TESTS](README_GUIDE_TESTS.md) and [README_GUIDE_PROJECT](README_GUIDE_PROJECT.md).",
     "[README_GUIDE_TESTS](../tests/README_GUIDE_TESTS.md), [README_GUIDE_STRUCTURE](../structure/README_GUIDE_STRUCTURE.md) "
     "and [README_GUIDE_RELEASE](../structure/README_GUIDE_RELEASE.md).", 1),
    ("code/README_GUIDE_CODE.md", "\n[README_GUIDE_TESTS](README_GUIDE_TESTS.md).\n", "\n[README_GUIDE_TESTS](../tests/README_GUIDE_TESTS.md).\n", 1),
    # one check tool, check_docs.py, not written yet -> named, not linked
    (MR, "[`check_links.py`](../../tools/check_links.py)", "`check_docs.py`", 1),
    (MR, "[`check_docs.py`](../../tools/check_docs.py)", "`check_docs.py`", 1),
    (MR, "`check_links.py` and `check_docs.py` report nothing.", "`check_docs.py` reports nothing.", 1),
    (HR, "[`check_links.py`](../../tools/check_links.py)", "`check_docs.py`", 1),
    # the audit file is not in docs/: named, not linked
    (MR, "[`AUDIT_MAIN_READMES.md`](main_readmes/AUDIT_MAIN_READMES.md)", "`AUDIT_MAIN_READMES.md`", 2),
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
