#!/usr/bin/env python3
"""apply_code_12.py - guide of code, chapters 3.5, 3.6, 4.2, 4.4 and 4.5 (second piece of step 6).

Notes describe the present (history only as a reason); `# Annotations` holds all that exists only
for type analysis; import through the folder what it exports; checklists as "look at whether".
It also removes three entries of "Open questions" that these decisions answer (`_common/` contents,
imports across folders, the `# Annotations` anchor).

Independent of the other scripts. Usage:  python apply_code_12.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('code/README_GUIDE_CODE.md', '### 3.5 The notes describe the present\n\n`_DESIGN_NOTES` describe the code **as it is now**. When the code changes, the notes are rewritten\nwith it. What changed over time belongs to the CHANGELOG.\n\n*Why:* the notes are a cover letter to the current code. A reader who finds the history there has to\nwork out which part is still true. What to put in them is in chapter 10.', '### 3.5 The notes describe the present\n\n`_DESIGN_NOTES` describe the code **as it is now**. When the code changes, the notes are rewritten\nwith it. What changed over time belongs to the CHANGELOG, and a list of "what is new since the last\nversion" has no place in the notes.\n\nHistory is welcome in one form only: as part of the explanation of a construction ("it used to be done\nthis way; that did not suit because ..."), which tells the next reader why the code is built as it is.\n\n*Why:* the notes are a cover letter to the current code. A reader who finds the history there has to\nwork out which part is still true. What to put in them is in chapter 10.\n\n*When not:* a short "formerly X, it did not suit because Y" stays where it spares the reader from trying\nX again.', 1),
    ('code/README_GUIDE_CODE.md', '### 3.6 Checklist\n\n* [ ] The file has three blocks in this order: imports, code, `_DESIGN_NOTES`.\n* [ ] Only a definition file (see 3.4) is without `_DESIGN_NOTES`.\n* [ ] The notes match the current code (they were rewritten together with it).', '### 3.6 Checklist\n\nLook at whether:\n\n* [ ] The file has three blocks in this order: imports, code, `_DESIGN_NOTES`.\n* [ ] Only a definition file (see 3.4) is without `_DESIGN_NOTES`.\n* [ ] The notes match the current code and are no list of changes; a former way appears only as the\n  reason for the current one.', 1),
    ('code/README_GUIDE_CODE.md', "| Part  | Anchor          | What goes there                                                                                |\n|:------|:----------------|:-----------------------------------------------------------------------------------------------|\n| 1     | none            | absolute imports: the standard library first, then other libraries                             |\n| 2     | `# Outers`      | relative imports with **more than one dot** (`..`, `...`): code from higher up                 |\n| 3     | `# Inners`      | relative imports with **exactly one dot**: neighbours in the same folder and below             |\n| 4     | `# Annotations` | definitions that belong to the file's annotations (`TypeVar`, `ParamSpec`), when there are any |", '| Part | Anchor          | What goes there                                                                                                      |\n|:-----|:----------------|:---------------------------------------------------------------------------------------------------------------------|\n| 1    | none            | absolute imports: the standard library first, then other libraries                                                   |\n| 2    | `# Outers`      | relative imports with **more than one dot** (`..`, `...`): code from higher up                                       |\n| 3    | `# Inners`      | relative imports with **exactly one dot**: neighbours in the same folder and below                                   |\n| 4    | `# Annotations` | everything that exists only for type analysis: an `if TYPE_CHECKING:` block with its imports, `TypeVar`, `ParamSpec` |', 1),
    ('code/README_GUIDE_CODE.md', '*Why:* a blank line is noise.', 'A type import stays under `# Annotations` even when it has more than one dot; it is not listed under\n`# Outers`:\n\n```python\nfrom typing import TYPE_CHECKING, TypeVar\n# Inners\nfrom ._helpers import build_context\n# Annotations\nif TYPE_CHECKING:\n    from ..rules import Rule\nT = TypeVar("T")\n```\n\n*When not:* an import that the code also uses at run time is not a type import: it stays where its dots\nput it (`# Outers` or `# Inners`).\n\n*Why:* a blank line is noise.', 1),
    ('code/README_GUIDE_CODE.md', '### 4.4 Across folders, to the folder\n\nObserved in the libraries: an import that crosses a folder goes to the **folder** (its `__init__.py`),\nnot to the file inside it, as in `from ...logic.keep import keep_between` and\n`from .._common.helpers import compile_pattern`. Neighbours inside one folder import each other by\nfile (`from .is_link_like import is_link_like`).\n\n*Why:* the `__init__.py` is the face of a folder (chapter 9), so the files behind it can be moved or\nrenamed without touching the code that uses it.', '### 4.4 Across folders, to the folder\n\nWhat a folder exports in its `__init__.py` is imported through the **folder**, not through the file inside\nit: `from ...logic.keep import keep_between`, `from .._common.helpers import compile_pattern`. An internal\nfile that the folder does not export is imported from the file (`from ._helpers.resolvers import resolve_param`),\nand so are neighbours inside one folder (`from .is_link_like import is_link_like`).\n\n*Why:* the `__init__.py` is the face of a folder (chapter 9), so the files behind it can be moved or\nrenamed without touching the code that uses it. What is not in the face is not meant for the outside.\n\n*When not:* where going through the folder would make a circle (the `__init__.py` imports the very file\nthat imports from it), import from the file.', 1),
    ('code/README_GUIDE_CODE.md', '### 4.5 Checklist\n\n* [ ] One block, no blank lines; absolute imports first.\n* [ ] Anchors in the order `# Outers`, `# Inners`, `# Annotations`, only where used.\n* [ ] `# Outers` has more than one dot, `# Inners` exactly one.\n* [ ] Imports across folders go to the folder, not to the file.', '### 4.5 Checklist\n\nLook at whether:\n\n* [ ] One block, no blank lines; absolute imports first.\n* [ ] Anchors in the order `# Outers`, `# Inners`, `# Annotations`, only where used.\n* [ ] `# Outers` has more than one dot, `# Inners` exactly one; what exists only for type analysis stands\n  under `# Annotations`.\n* [ ] What a folder exports is imported through the folder; an internal file it does not export, from the file.', 1),
    ('code/README_GUIDE_CODE.md', '* **`_common/` contents.** Its sub-folders are called `helpers/` and `validations/`, without an\n  underscore (they are internal by their parent). To confirm that this is intended.\n', '', 1),
    ('code/README_GUIDE_CODE.md', '* **Imports across folders** go to the folder (through its `__init__.py`), and neighbours import by\n  file. Observed in the code (4.4); to confirm that it is a deliberate practice.\n', '', 1),
    ('code/README_GUIDE_CODE.md', '* **`# Annotations` anchor:** in the seven libraries it is rare. Five files hold `TypeVar` or\n  `ParamSpec` definitions under it, one of them also a module sentinel (`_PENDING`), and the\n  `__init__.py` of `extractor` uses it for re-exports of its `annotations` folder. To confirm what it is\n  meant for.\n', '', 1)]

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
