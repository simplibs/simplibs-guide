#!/usr/bin/env python3
"""apply_code_11.py - guide of code, chapters 2.1, 2.5, 2.6 and 2.8 (first piece of step 6).

Levels 00 to 03+; the underscore on folders and files; where a brick lives (lowest common
ancestor, `_common`, `_helpers`); the checklist as "look at whether". Each rule has a "when not".

Independent of the other scripts. Usage:  python apply_code_11.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('code/README_GUIDE_CODE.md', '### 2.1 Three levels\n\n| Level  | Role                                                                                   | Examples                                                                    |\n|:-------|:---------------------------------------------------------------------------------------|:----------------------------------------------------------------------------|\n| **01** | Foundations: general bricks everybody uses. Kept small on purpose.                     | `sentinels`, `exception`, `rules`, `validate`, `types`, `actions`, `object` |\n| **02** | Domain libraries: extend level 01 with their own actions, rules and ready annotations. | `path`, `file`, `text`, `cli`                                               |\n| **03** | Consumers: care only about their own logic and produce values.                         | `extractor` and its add-ons                                                 |\n\n*Why:* if `rules` and `types` held every rule anybody could need, they would swell and lose their\nlightness. They keep the general bricks (containers, basic types); everything specific lives in the\ndomain library. The rules for paths are in `path.rules`, because a user who needs path rules most\nlikely needs other path code too, and goes to that library for all of it.', '### 2.1 Levels\n\n| Level   | Role                                                                                                          | Examples                                                                    |\n|:--------|:--------------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------|\n| **00**  | The ground: the guides, the templates and the tools for making libraries. No library code that others import. | `simplibs-guide`                                                            |\n| **01**  | Foundations: general bricks everybody uses. Kept small on purpose.                                            | `sentinels`, `exception`, `rules`, `validate`, `types`, `actions`, `object` |\n| **02**  | Extensions of level 01 for one purpose: their own actions, rules and ready annotations.                       | `path`, `file`, `text`, `cli`                                               |\n| **03+** | Specialised libraries on top of levels 01 and 02: they care about their own logic and produce values.         | `extractor` and its add-ons                                                 |\n\n*Why:* if `rules` and `types` held every rule anybody could need, they would swell and lose their\nlightness. They keep the general bricks (containers, basic types); everything specific lives in the\ndomain library. The rules for paths are in `path.rules`, because a user who needs path rules most\nlikely needs other path code too, and goes to that library for all of it.\n\n*When not:* the levels say what a library builds on; they are a help for the map\n([1.2](#12-the-structure-is-a-map)), not a rule. A library that fits none of them neatly does not have to be\nforced into one.', 1),
    ('code/README_GUIDE_CODE.md', '### 2.5 Underscore means internal\n\n**A leading underscore on a file or a folder marks internal code.**\n\n*Why:* internal code is called only by logic that has already validated its input. It therefore does\nnot validate again (chapter 7), and it does not leave the library. The underscore shows this from the\ntree, with no need to read anything.', '### 2.5 Underscore means internal\n\nA leading underscore marks internal code. It is used in two ways:\n\n* **A folder with an underscore** (`_helpers/`, `_common/`): nothing from it leaves the library. The folders\n  inside it carry no underscore, because the first one already says it (`_common/helpers/`, not\n  `_common/_helpers/`).\n* **A file with an underscore** (for example `_split_lines.py`) is a helper private to its folder: only the\n  files of that folder use it.\n\n*Why:* internal code is called only by logic that has already validated its input. It therefore does\nnot validate again (chapter 7), and it stays where it belongs: the helper of a folder in its folder, the\nrest in the library. The underscore shows this from the tree, with no need to read anything.\n\n*When not:* the underscore is for code that really is internal. A name that other libraries are meant to\nimport does not get one, however small its file is.', 1),
    ('code/README_GUIDE_CODE.md', '### 2.6 Where a brick lives\n\nThe same brick has three possible homes, depending on who needs it:\n\n1. **Only one logic uses it:** it lies next to it, in a `_helpers/` or `_validations/` folder of that\n   domain.\n2. **Several domains of the library use it:** it goes to `_common/`. For example\n   `compile_pattern` serves `keep_between` and the other functions of `text`.\n3. **More libraries need it:** the library that owns it exports it, or it gets a library of its own\n   (`simplibs-sentinels`, `simplibs-exception`).\n\n*Why:* a brick placed at the right level is found where it is expected, and nothing is duplicated.', '### 2.6 Where a brick lives\n\nA brick usually lives at the lowest common ancestor of the logic that uses it, so it has three possible\nhomes:\n\n1. **One folder uses it** (one logic, or several files of one folder): it lies in the `_helpers/` of that\n   folder, or in `_validations/` when it is a check. A brick that one file alone needs can also be an\n   underscore file next to it (2.5).\n2. **Several folders of the library use it:** it goes to `_common/`, placed in the lowest folder that\n   contains all its users. For example `compile_pattern` serves `keep_between` and the other functions of\n   `text`, so it lives in `text/_common/helpers/compile_pattern.py`. If the process above those folders uses\n   it too, it lives with that process, in its `_helpers/`.\n3. **More libraries need it:** the library that owns it exports it, or it gets a library of its own\n   (`simplibs-sentinels`, `simplibs-exception`).\n\n*Why:* a brick placed at the right level is found where it is expected, and nothing is duplicated.\n\n*When not:* a few lines used in two places, with no sign that they will grow, may stay as two copies;\na shared brick that nobody can name is noisier than the copy ([1.7](#17-a-middle-way-not-a-dogma)).', 1),
    ('code/README_GUIDE_CODE.md', '### 2.8 Checklist\n\n* [ ] Every logic file holds one logic and is named after it, in the case of its kind.\n* [ ] Internal pieces sit in underscore files or folders and are not called from outside the library.\n* [ ] A shared brick lives at the lowest level that fits all its users.\n* [ ] Actions contain no logic of their own.', '### 2.8 Checklist\n\nLook at whether:\n\n* [ ] Every logic file holds one logic and is named after it, in the case of its kind.\n* [ ] Internal pieces sit in underscore files or folders, are not called from outside the library, and\n  the folders inside an underscore folder carry no underscore.\n* [ ] A shared brick lives in the lowest common folder of its users.\n* [ ] Actions contain no logic of their own.', 1)]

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
