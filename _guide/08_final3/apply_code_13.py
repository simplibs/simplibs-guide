#!/usr/bin/env python3
"""apply_code_13.py - guide of code, chapters 5.1, 5.2, 5.3 and 5.6 (third piece of step 6).

The signature as an ideal (one parameter per line, a lone `self` either way); docstring sections
after the Google style plus the two own ones (`Init Params`, `Validation pipeline`); the first sentence
of 5.3 softened; the checklist as "look at whether". It also removes four entries of "Open questions"
that these decisions answer (two parameters, method signatures, history in notes, section names).

Independent of the other scripts. Usage:  python apply_code_13.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('code/README_GUIDE_CODE.md', '### 5.1 The signature\n\n**Each parameter has its own line.** A function with a single parameter may stay on one line.\n\n```python\ndef is_blank(line: str) -> bool:\n```\n\n*Why:* one glance tells whether the function takes one, two or many parameters, and the return type\nstands apart on the closing line. Adding or removing a parameter changes one line.\n\nHow it looks in the libraries: a function with no parameter, or with one, mostly keeps a single line\n(153 of 174); with three or more it is always split; with two it is split in about three of four\ncases (the others are mostly internal helpers), so both forms occur. Options that must be named come\nafter `*`, and a catch-all `**overrides` goes last (see `keep_between` in 3.2 and `extract` in 5.4).', '### 5.1 The signature\n\nThe ideal is that **each parameter has its own line**, which works as an optical anchor. A function with a\nsingle parameter may stay on one line, and a method that has only `self` may be written either way, as the\nsituation asks.\n\n```python\ndef is_blank(line: str) -> bool:\n```\n\nA function with more parameters is split, for example:\n\n```python\ndef read_lines(\n    path: Path,\n    *,\n    encoding: str = "utf-8",\n) -> list[str]:\n```\n\n*Why:* one glance tells whether the function takes one, two or many parameters, and the return type\nstands apart on the closing line. Adding or removing a parameter changes one line.\n\nHow it looks in the libraries: a function with no parameter, or with one, mostly keeps a single line;\nwith three or more it is split; with two both forms occur (the one-line ones are mostly internal\nhelpers). Options that must be named come after `*`, and a catch-all `**overrides` goes last (see\n`keep_between` in 3.2 and `extract` in 5.4).\n\n*When not:* two short parameters in an internal helper may stay on one line when that reads better.\nThis is a preference, not a rule.', 1),
    ('code/README_GUIDE_CODE.md', 'Further points:\n\n* **The first sentence stands alone**', 'The sections follow the Google style: `Args:`, `Returns:`, `Raises:` and `Yields:`, with `Example:` where it\nhelps. The definition files of validated types (3.4) add two sections of their own, `Init Params:` and\n`Validation pipeline:`, for what a hover has to show there.\n\n*When not:* a one-line docstring needs no sections, and an `Args` entry that only repeats the name of the\nparameter is noise (1.1).\n\nFurther points:\n\n* **The first sentence stands alone**', 1),
    ('code/README_GUIDE_CODE.md', '* **`Example` is added only when it saves the reader from reading the code.**', '* **`Example` is added when it saves the reader from reading the code,** not by default.', 1),
    ('code/README_GUIDE_CODE.md', '**The body is divided into steps. Each step has a short numbered comment above it.**', '**The body is divided into steps, and each step has a short numbered comment above it.** That is the usual\nform; the exception is named below.', 1),
    ('code/README_GUIDE_CODE.md', '### 5.6 Checklist\n\n* [ ] Parameters are one per line (one parameter may stay on the line).\n* [ ] External docstring: first sentence standalone, `Args`, `Returns`, specific `Raises` only.\n* [ ] Internal docstring: short, without `Raises`.\n* [ ] The body has numbered steps; the numbers head steps, not lines.\n* [ ] Deep branching is moved into helpers, unless it is one tight loop.\n* [ ] One- and two-line pieces were not extracted without a reason.', '### 5.6 Checklist\n\nLook at whether:\n\n* [ ] Parameters are one per line (one parameter, or a lone `self`, may stay on the line).\n* [ ] External docstring: first sentence standalone, `Args`, `Returns`, and `Raises` for specific errors.\n* [ ] Internal docstring: short, without `Raises`.\n* [ ] The sections are named `Args`, `Returns`, `Raises`, `Yields` (not `Params`, `Return`).\n* [ ] The body has numbered steps; the numbers head steps, not lines.\n* [ ] Deep branching is moved into helpers, unless it is one tight loop.\n* [ ] One- and two-line pieces were not extracted without a reason.', 1),
    ('code/README_GUIDE_CODE.md', '* **A signature with two parameters:** both forms occur (split in about three of four cases). To\n  confirm the default.\n', '', 1),
    ('code/README_GUIDE_CODE.md', '* **Method signatures.** `HasRemainder.__init__` keeps `(self, divisor, remainder)` on one line, while\n  `ParameterCollector.get_ordered_params` splits even a lone `self`. To confirm how `self` counts.\n', '', 1),
    ('code/README_GUIDE_CODE.md', '* **History in notes.** 4 files have a section *Fixed From the Old Version* in their `_DESIGN_NOTES`, which\n  is a change history (3.5). To rewrite them as the current state, or to allow it.\n', '', 1),
    ('code/README_GUIDE_CODE.md', '* **Docstring section names.** 2 file(s) use `Params:` and `Return:` (e.g. the helper\n  `is_non_negative_integer`), everywhere else `Args:` and `Returns:`. To confirm the second.\n', '', 1)]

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
