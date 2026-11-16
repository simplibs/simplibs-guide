#!/usr/bin/env python3
"""apply_code_15.py - guide of code, chapters 3.4, 8.4, 8.5, 10 and the templates (fifth piece of step 6).

One question decides whether a file has notes (3.4, 8.4); the title of the notes needs only the name (10.1);
a former way is allowed only as a reason (10.4); checklists as "look at whether". Templates: the title phrase
is optional, an optional `# Annotations` anchor in the logic-function and class templates, and a damaged
import line in logic_function.py.tmpl (`from docs` + `<package> import <Name>`) is mended to
`from ..<package> import <Name>`. It also removes two entries of "Open questions".

Independent of the other scripts. Usage:  python apply_code_15.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('code/README_GUIDE_CODE.md', '*When not:* a **constant** gets notes even when it is one line, because it carries relations and\nlogic worth explaining. The same goes for the annotations of the domain libraries (`RecursionDepth`\ncarries a decision) and for a preset that has a use to explain. The line is drawn by one question: does the\nfile hold something to explain that its docstring does not?', '*When not:* the same question decides for every kind of file. A constant, an annotation of a domain library\n(`RecursionDepth` carries a decision) and a preset get notes when they have something to explain that their\ndocstring does not (`CLEANUP_WHITESPACE` explains how it is meant to be used); a plain composition goes without.', 1),
    ('code/README_GUIDE_CODE.md', 'Both are\n`UPPER_SNAKE_CASE`, typed with `Final`, and a constant has notes even when it is one line, because the notes\nhold what the value is for and how it is used.', 'Both are\n`UPPER_SNAKE_CASE` and typed with `Final`. Either has notes when there is something to explain beyond its\ndocstring, such as what the value is for and how it is used (3.4 asks the same question for every file).', 1),
    ('code/README_GUIDE_CODE.md', '### 8.5 Checklist\n\n', '### 8.5 Checklist\n\nLook at whether:\n\n', 1),
    ('code/README_GUIDE_CODE.md', '### 10.1 The shape\n\nThe notes are free in content and fixed in two places:\n\n* **The title:** `# <name> — <a short phrase>`, for instance `# keep_between — From Marker to Marker`.\n* **`## Purpose`** as the first section (in 574 of 632 notes in the libraries).\n\nEverything else is chosen to fit the code. The length goes with it: the median is 17 lines, nine in ten are\nshorter than 46, and the longest is 194.', '### 10.1 The shape\n\nThe notes are free in content and fixed in two places:\n\n* **The title:** `# <name>`, usually with a short phrase after a dash, for instance\n  `# keep_between — From Marker to Marker`. The name is the part to keep; the phrase is optional.\n* **`## Purpose`** as the first section, in most notes.\n\nEverything else is chosen to fit the code, and so is the length: a note is often a dozen or two lines, and a\nfew run long.', 1),
    ('code/README_GUIDE_CODE.md', 'Notes grow with the code, also after the first test run. When the code changes, the notes are rewritten with it\n(3.5).', 'Notes grow with the code, also after the first test run. When the code changes, the notes are rewritten with it\n(3.5). A former way appears in them only as the reason for the present one, not as a list of changes.', 1),
    ('code/README_GUIDE_CODE.md', '### 10.5 Checklist\n\n* [ ] A title with a short phrase, then `## Purpose`.\n* [ ] Only what is worth keeping, and what is not obvious from the code or its docstring.\n* [ ] The current state, not a story of changes.', '### 10.5 Checklist\n\nLook at whether:\n\n* [ ] A title with the name (the phrase is optional), then `## Purpose`.\n* [ ] Only what is worth keeping, and what is not obvious from the code or its docstring.\n* [ ] The current state; a former way only as the reason for the present one.', 1),
    ('code/README_GUIDE_CODE.md', '* **Presets and notes.** 3.4 draws the line by one question (is there something to explain beyond the docstring?).\n  `CLEANUP_WHITESPACE` has notes because it explains how it is meant to be used. To confirm that a preset with a\n  use to explain keeps its notes, and that only the plain compositions of `simplibs-types` go without.\n', '', 1),
    ('code/README_GUIDE_CODE.md', '* **The title of the notes.** `# <name> — <a short phrase>` is used throughout the libraries; to confirm it as the\n  default.\n', '', 1),
    ('code/templates/logic_function.py.tmpl', 'from docs\n<package> import <Name>', 'from ..<package> import <Name>', 1),
    ('code/templates/logic_function.py.tmpl', 'from ._helpers import <helper>\n', 'from ._helpers import <helper>\n# Annotations\n# OPTIONAL: only for what exists for the type analysis (a TypeVar, a ParamSpec, an `if TYPE_CHECKING:` block,\n# chapter 4.2 of the guide). Delete these two lines if the file has none.\n', 1),
    ('code/templates/class.py.tmpl', 'from ._methods import <entry_function>\n', 'from ._methods import <entry_function>\n# Annotations\n# OPTIONAL: only for what exists for the type analysis (a TypeVar, a ParamSpec, an `if TYPE_CHECKING:` block,\n# chapter 4.2 of the guide). Delete these two lines if the file has none.\n', 1),
    ('code/templates/logic_function.py.tmpl', '# <function_name> — <a short phrase>', '# <function_name> — <a short phrase, optional>', 1),
    ('code/templates/rule.py.tmpl', '# <RuleName> — <a short phrase>', '# <RuleName> — <a short phrase, optional>', 1),
    ('code/templates/class.py.tmpl', '# <ClassName> — <a short phrase>', '# <ClassName> — <a short phrase, optional>', 1),
    ('code/templates/definition.py.tmpl', '# <TypeName> — <a short phrase>', '# <TypeName> — <a short phrase, optional>', 1),
    ('code/templates/definition.py.tmpl', '# <NAME> — <a short phrase>', '# <NAME> — <a short phrase, optional>', 1),
    ('code/templates/raiser.py.tmpl', '# raise_<error> — <a short phrase>', '# raise_<error> — <a short phrase, optional>', 1),
    ('code/templates/raiser.py.tmpl', '# validate_<param>_is_<what> — <a short phrase>', '# validate_<param>_is_<what> — <a short phrase, optional>', 1)]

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
