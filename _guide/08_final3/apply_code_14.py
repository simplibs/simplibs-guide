#!/usr/bin/env python3
"""apply_code_14.py - guide of code, chapters 6.4, 6.7, 7.7, 7.8, the raiser example and the `error_name`
section (fourth piece of step 6).

`error_name` as a code in `UPPER_SNAKE_CASE` with the reasons; no spaces around `=` in the keyword
arguments of a call; `_methods/` and the underscore rule of 2.5; checklists as "look at whether".
The raiser example in section_code_validation_exceptions.md is rewritten in the new form.
It also removes two entries of "Open questions" (`error_name`, spaces around `=`).

Independent of the other scripts. Usage:  python apply_code_14.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('code/README_GUIDE_CODE.md', '### 6.4 The `_methods/` folder\n\n```\n_methods/\n├── __init__.py                  ◄── exports only the entry functions\n├── add_param.py                 ◄── named after the method; the entry function\n├── _find_colliding_name.py      ◄── its private parts, with an underscore\n└── validations/                 ◄── the errors of the class (raisers)\n```\n\n* **One file per method**, named after it. The entry function has the same name.\n* **Private parts of a method** carry a leading underscore, in the file and in the function.\n* **`__init__.py` exports only the entry functions.** Its notes hold the table of components.\n* **The raisers of the class** live in `_methods/validations/`.\n\n*Why:* the name of a function is the name of its method, so it is clear at a glance which logic belongs to\nwhich method, and a function that breaks is opened on its own.', '### 6.4 The `_methods/` folder\n\n```\n_methods/\n├── __init__.py                  ◄── exports only the entry functions\n├── add_param.py                 ◄── named after the method; the entry function\n├── _find_colliding_name.py      ◄── its private parts, with an underscore\n└── validations/                 ◄── the errors of the class (raisers)\n```\n\n* **One file per method**, named after it. The entry function has the same name.\n* **Private parts of a method** carry a leading underscore, in the file and in the function.\n* **`__init__.py` exports only the entry functions.** Its notes hold the table of components.\n* **The raisers of the class** live in `_methods/validations/`.\n\n`_methods/` has an underscore, so everything in it is internal and the folders inside carry none\n(`validations/`, 2.5). A file with an underscore is a private part of one method, used only in this folder.\n\n*Why:* the name of a function is the name of its method, so it is clear at a glance which logic belongs to\nwhich method, and a function that breaks is opened on its own.\n\n*When not:* a method whose logic is a few lines stays in the class and has no file here (5.5).', 1),
    ('code/README_GUIDE_CODE.md', '### 6.7 Checklist\n\n* [ ] The class holds state, constructor and thin methods; longer logic is in `_methods/`.\n* [ ] The function behind a method gets the state as arguments and carries the name of the method.\n* [ ] Private parts have an underscore; `__init__.py` exports only the entry functions.\n* [ ] `_DESIGN_NOTES` of the class explain the state and why it is built this way.', '### 6.7 Checklist\n\nLook at whether:\n\n* [ ] The class holds state, constructor and thin methods; longer logic is in `_methods/`.\n* [ ] The function behind a method gets the state as arguments and carries the name of the method.\n* [ ] Private parts have an underscore; `__init__.py` exports only the entry functions.\n* [ ] `_DESIGN_NOTES` of the class explain the state and why it is built this way.', 1),
    ('code/README_GUIDE_CODE.md', '### 7.7 `error_name`\n\n`UPPER_SNAKE_CASE`, such as `PARAM_NOT_TYPE_ERROR`. It is meant to be unambiguous and easy to find with a search\n(201 of 225 uses in the code). Libraries differ in whether the name carries a library prefix, so this is\ndescribed in the Open questions.', '### 7.7 `error_name`\n\nUsually `UPPER_SNAKE_CASE`, such as `PARAM_NOT_TYPE_ERROR`. The name is a **code**, not a sentence, and\nthat is the reason for the form:\n\n* it is exported unchanged in `to_dict()` and `to_json()`, and in the `LOG` mode it goes into a\n  machine-readable `key=value` line, where one token needs no quotes;\n* one token is easy to find with a search, to select with a double click and to compare in a test;\n* if a reader prefers spaces, the display may show `_` as a space (a banner can do it); the stored name\n  stays the code, and the way back from a text with spaces to a code is not safe.\n\nA prefix with the name of the library is free: some names carry it and the guide does not ask for it.\nIn the call, keyword arguments are written without spaces around `=` (`error_name="..."`), as PEP 8 has it.\nA signature that has both an annotation and a default value keeps its spaces (`encoding: str = "utf-8"`).\n\n*When not:* a name that has to match an outside code (a standard, a status) may keep the form of that\ncode.', 1),
    ('code/README_GUIDE_CODE.md', '### 7.8 Checklist\n\n* [ ] External entrances are validated; internal code is not.\n* [ ] Fast code uses the chain of conditions; the rest uses `@validate_call`.\n* [ ] A repeated check is skipped with `_validate_call=False`.\n* [ ] Each error has a `raise_…` or `validate_…` function in `_validations/`, one per file.\n* [ ] The error card has the fullest sensible form and an exception from `simplibs-exception`.', '### 7.8 Checklist\n\nLook at whether:\n\n* [ ] External entrances are validated; internal code is not.\n* [ ] Fast code uses the chain of conditions; the rest uses `@validate_call`.\n* [ ] A repeated check is skipped with `_validate_call=False`.\n* [ ] Each error has a `raise_…` or `validate_…` function in `_validations/`, one per file.\n* [ ] The error card has the fullest sensible form and an exception from `simplibs-exception`.\n* [ ] `error_name` is a code (`UPPER_SNAKE_CASE`) and the keyword arguments of the call have no spaces around `=`.', 1),
    ('code/README_GUIDE_CODE.md', '* **`error_name` format and prefix.** `UPPER_SNAKE_CASE` is the clear majority (201 of 225), but `signature`\n  writes it with spaces (`"DUPLICATE PARAMETER ERROR"`). Whether a name carries a library prefix, is made by\n  the rule, or is told apart by class only is not decided (`check_docs.py` expects one prefix per library).\n', '', 1),
    ('code/README_GUIDE_CODE.md', '* **Spaces around `=` in the keyword arguments of an error call.** Almost everywhere there are none; only the\n  raisers of `signature` have them (`error_name = …`). To confirm the default (none).\n', '', 1),
    ('code/sections/section_code_validation_exceptions.md', '    raise ParamError(\n        error_name = "DUPLICATE PARAMETER ERROR",\n        label = "param.name",\n        value = param.name,\n        expected  = "a unique parameter name",\n        problem = problem,\n        how_to_fix = (\n            f"Ensure that the parameter name \'{param.name}\' is unique within the signature.",\n            "If you intend to overwrite existing parameters, set \'accept_double=True\' in the collector.",\n            "Check if you are accidentally adding the same source or function multiple times.",\n        ),\n        exception = ValueError,\n    )', '    raise ParamError(\n        error_name="DUPLICATE_PARAMETER_ERROR",\n        label="param.name",\n        value=param.name,\n        expected="a unique parameter name",\n        problem=problem,\n        how_to_fix=(\n            f"Ensure that the parameter name \'{param.name}\' is unique within the signature.",\n            "If you intend to overwrite existing parameters, set \'accept_double=True\' in the collector.",\n            "Check if you are accidentally adding the same source or function multiple times.",\n        ),\n        exception=ValueError,\n    )', 1),
    ('code/sections/section_code_validation_exceptions.md', '## `error_name`\n\nIn the code, `UPPER_SNAKE_CASE` is by far the most used (201 of 225 uses), for instance\n`PARAM_NOT_TYPE_ERROR`. The name is meant to be unambiguous and easy to find with a search.\n\n*Where it differs:* the `signature` library writes the name with spaces (`"DUPLICATE PARAMETER ERROR"`) and\nspaces around `=` in the keyword arguments of the call. Whether names carry a library prefix, or are made by\nthe rule, or are told apart by class only, is not decided; see the Open questions of the guide.', '## `error_name`\n\nUsually `UPPER_SNAKE_CASE`, such as `PARAM_NOT_TYPE_ERROR`. The name is a code, not a sentence: it is exported\nunchanged in `to_dict()` and `to_json()`, it goes into the `key=value` line of the `LOG` mode as one token, and\nit is easy to find with a search. If a reader prefers spaces, the display may show `_` as a space.\n\nA prefix with the name of the library is free; the guide does not ask for one. Keyword arguments of the call\nhave no spaces around `=` (`error_name="..."`), as in PEP 8.\n\n*When not:* a name that has to match an outside code (a standard, a status) may keep the form of that code.', 1)]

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
