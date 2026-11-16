#!/usr/bin/env python3
"""apply_hub_19.py - the guide hub and the threads of a new library (step 7).

Run it AFTER the batch hub_batch_02.txt has been turned into files (create_files.py hub_batch_02.txt):
the new files are the targets of the links written here.

COLLABORATION: "Threads of a new library" names the three briefs, the table of the hub and the two
templates; the open questions they answer are removed. Workflow and COLLABORATION go back to the hub
(no more going back to each other); the "Back to the guide" links of the code and tests guides now find it.

Independent of the other scripts. Usage:  python apply_hub_19.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('collaboration/README_GUIDE_COLLABORATION.md', 'A new library is made in three threads: **code, tests, and documentation with the upload.** Each gets only its own parts of the guide and a brief (the tests have one: [`TESTS_BRIEF.md.tmpl`](../tests/templates/TESTS_BRIEF.md.tmpl)).\nReviewing an older library is the case where the whole guide is handed over.', 'A new library is made in three threads, **one after another**: **code** (the content of `src/`), **tests**, and **documentation with the upload** (the README, `docs/`, the project files, the CHANGELOG, a check of all the files, and the upload at the end).\nEach gets only its own parts of the guide and a brief: [`CODE_BRIEF`](../code/templates/CODE_BRIEF.md.tmpl), [`TESTS_BRIEF`](../tests/templates/TESTS_BRIEF.md.tmpl) and [`DOCS_BRIEF`](../readme/templates/DOCS_BRIEF.md.tmpl).\nWhat to attach to which thread is in [the table of the guide](../README_GUIDE.md#a-library-in-three-threads). A thread opens with a [first message](templates/FIRST_MESSAGE.md.tmpl) and ends with a [hand-over](templates/HANDOVER.md.tmpl).\nReviewing an older library is the case where the whole guide is handed over.', 1),
    ('collaboration/README_GUIDE_COLLABORATION.md', '* **The packages for a thread** (which parts of the guide to attach for which work) as a table: not written yet. It goes together with the briefs for code and for documentation; the tests brief exists.\n', '', 1),
    ('collaboration/README_GUIDE_COLLABORATION.md', '* **A template for the first message** of a thread and **a template for the hand-over** do not exist; the lists above are all there is.\n', '', 1),
    ('collaboration/README_GUIDE_COLLABORATION.md', '[⬅️ Back to README_GUIDE_WORKFLOW](README_GUIDE_WORKFLOW.md)', '[⬅️ Back to the guide](../README_GUIDE.md)', 1),
    ('collaboration/README_GUIDE_WORKFLOW.md', '[⬅️ Back to README_GUIDE_COLLABORATION](README_GUIDE_COLLABORATION.md)', '[⬅️ Back to the guide](../README_GUIDE.md)', 1),
    ('code/README_GUIDE_CODE.md', '[⬅️ Back to the guide](README_GUIDE.md)', '[⬅️ Back to the guide](../README_GUIDE.md)', 2),
    ('tests/README_GUIDE_TESTS.md', '[⬅️ Back to the guide](README_GUIDE.md)', '[⬅️ Back to the guide](../README_GUIDE.md)', 1)]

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
