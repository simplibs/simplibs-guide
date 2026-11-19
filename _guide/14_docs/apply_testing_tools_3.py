#!/usr/bin/env python3
"""Batch 3: the exception class card and the section 'Blades and atomic asserts'.

Run from the root of the guide (the folder that holds `docs/`), or pass --root.

* Each find-text must match exactly once, otherwise nothing is written.
* An edit whose new text is already in the file is skipped (already applied).
* --dry-run only reports what would happen.
* CRLF / LF of the file is kept.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REL = Path("docs/tests/sections/section_testing_tools.md")

EDITS: list[tuple[str, str, str]] = []


def edit(label: str, old: str, new: str) -> None:
    EDITS.append((label, old, new))


# ------------------------------------------------------------------------ TOC
edit(
    "table of contents: new section",
    r"""* [`assert_round_trip`](#assert_round_trip)
* [Open questions](#open-questions)""",
    r"""* [`assert_round_trip`](#assert_round_trip)
* [Blades and atomic asserts](#blades-and-atomic-asserts)
* [Open questions](#open-questions)""",
)

# ------------------------------------------------------ assert_exception_class
edit(
    "exception class: what it tests",
    r"""* **`assert_exception_class(subtests, MyError)`** tests a custom exception class: the inheritance hierarchy, the class defaults, the constructor and,
  with `deep_check`, the public API and the serializers. It returns the instance created in the defaults phase.""",
    r"""* **`assert_exception_class(subtests, MyError)`** tests a custom exception class: the inheritance hierarchy (a gate: when it is broken nothing else runs),
  the class defaults and, with `deep_check`, the constructor and the public API with the serializers (`to_dict`, `to_json`, …). It returns the instance created in the defaults phase.""",
)

edit(
    "exception class: Confirmed by",
    r"""* **Use when:** a library defines its **own exception classes**. One call, one test per class:""",
    r"""* **Use when:** a library defines its **own exception classes**. One call, one test per class (*confirmed by* the README of the toolkit and its examples):""",
)

edit(
    "exception class: watch for",
    r"""* **`exceptions_bulk_test`** runs a matrix of classes, `FuncCase` scenarios and validation functions in one test.""",
    r"""Watch for:

* **The inheritance check is a gate.** A class that is not a `BaseException` and a `SimpleExceptionData` stops the run there, so one broken base gives one clear failure instead of a pile of crashes. `expected_parents` takes one class or a tuple of them.
* **The defaults phase reads only what the class body declares itself** (`exc_class.__dict__`). A default inherited from a parent is not checked here.
* **How strictly texts are compared:** by default a field matches when it *contains* the expected text; `startswith=True` asks for a prefix and `exact_match=True` for equality. The constructor phase always compares exactly.
* **`verbose_constructor`** keeps the constructor phase as one subtest, even with `verbose=True`; switch it on only when the constructor fails and you want every field listed.
* **`deep_check=False` is the quick pass:** inheritance and defaults only. It says nothing about the constructor or the serializers.
* **The returned instance** is a parameterless one; it is meant for a plain test beside the call, for example how `str()` of the class looks.

* **`exceptions_bulk_test`** runs a matrix of classes, `FuncCase` scenarios and validation functions in one test.""",
)

edit(
    "exception class: blank line before the rule",
    r"""[▲ Back to top](#-table-of-contents)
---

## `assert_profile`""",
    r"""[▲ Back to top](#-table-of-contents)

---

## `assert_profile`""",
)

# ---------------------------------------------------------- the new section
edit(
    "new section: blades and atomic asserts (and a blank line before the next rule)",
    r"""[▲ Back to top](#-table-of-contents)
---

## Open questions""",
    r"""[▲ Back to top](#-table-of-contents)

---

## Blades and atomic asserts

The big tools are facades over small asserts. The small ones are described with the tool they belong to: [the six checks of the rule contract](#assert_rule_contract), [the blades of an action](#assert_action-and-assert_action_alias), [the three blades of a profile](#assert_profile) and [the object family](#the-object-family). What is left here are the atomic asserts and the helpers of the exception toolkit, the layer under `assert_exception_class` and [`assert_exception_function`](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md).

The rule of thumb: **reach for the facade.** An atomic assert alone is for fixing one failing phase, or for a case the facade cannot express. They all take the same `subtests`, `verbose` and `intro` as the facade.

| Assert | Checks | Call it alone when |
|---|---|---|
| `assert_class_inheritance` | the class derives from `BaseException`, `SimpleExceptionData` and the `expected_parents` | while fixing a broken hierarchy; otherwise it is the gate of `assert_exception_class` |
| `assert_class_defaults` | a parameterless instance carries the defaults declared in the class body | while fixing that phase |
| `assert_class_constructor` | the constructor accepts and stores all twelve fields (`message`, `value`, `label`, `expected`, `problem`, `context`, `how_to_fix`, `error_name`, `exception`, `get_location`, `skip_locations`, `oneline`) | while fixing that phase; `deep_check=False` skips it in the facade |
| `assert_class_interface` | `str`, `repr`, `to_dict`, `to_debug_dict` and `to_json` exist and return the right types | while fixing that phase; `deep_check=False` skips it in the facade |
| `assert_exception_fields` | chosen fields of an exception instance; by *containing* the text, with `startswith=True` by prefix, with `exact_match=True` by equality | **often**: on the instance that `assert_exception_class` or `assert_function_raises` returns, to pin one more field than the contract does |
| `assert_function_callable` | the target is callable | rarely; it is the first step of `assert_exception_function` |
| `assert_function_raises` | calling the function with `invalid_params` raises (the expected type, when given), and it returns the caught exception; a call that raises nothing is reported at once | when you want the raising check without the field checks |
| `assert_function_valid_input` | calling the function with `valid_params` completes without an exception | when a function has only a happy path to prove |

And three helpers, imported from `simplibs.exception.testing.tools`:

| Helper | What it is | Use when |
|---|---|---|
| `Kwargs(...)` | an immutable mapping that says "these are keyword arguments", so a dict is not taken for one positional value | in `valid_params` / `invalid_params` whenever the function takes keywords; a trailing `Kwargs` after positional arguments is expanded |
| `FuncCase(...)` | a declarative scenario: `func`, `exception_type`, `invalid_params`, optional `valid_params` and the expected fields; `.run_test(subtests, …)` runs it through `assert_exception_function` | with `exceptions_bulk_test`; our convention is one plain test per raiser, so only there |
| `maybe_subtest(subtests, name=…, verbose=…)` | a context manager: a real subtest with `verbose=True`, a plain pass-through with `False` | in any assert of your own that should have the same `verbose` switch as the others |

[README of the class asserts](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/asserts/README_ASSERTS_CLASS.md) ·
[of the function asserts](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/asserts/README_ASSERTS_FUNCTIONS.md) ·
[of the field assert](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/asserts/README_ASSERTS_FIELDS.md) ·
[`Kwargs`](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/tools/README_KWARGS.md) ·
[`FuncCase`](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/tools/README_FUNC_CASE.md) ·
[`maybe_subtest`](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/tools/README_MAYBE_SUBSET.md)

[▲ Back to top](#-table-of-contents)

---

## Open questions""",
)

# -------------------------------------------------------------- open questions
edit(
    "open questions: building block of a new tool",
    r"""* **A guide for building a new testing tool** (the shared contract above is its beginning) is still missing; every tool of this catalog has a README of its own.""",
    r"""* **A guide for building a new testing tool** (the shared contract above is its beginning, `maybe_subtest` its building block) is still missing; every tool of this catalog has a README of its own.""",
)


def detect_newline(raw: bytes) -> str:
    return "\r\n" if b"\r\n" in raw else "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="folder that holds docs/ (default: current folder)")
    parser.add_argument("--dry-run", action="store_true", help="report only, write nothing")
    args = parser.parse_args()

    root = Path(args.root)
    path = root / REL
    if not path.is_file():
        found = list(root.rglob("section_testing_tools.md"))
        if len(found) != 1:
            print(f"ERROR: {REL} not found under {root.resolve()} ({len(found)} candidates).")
            return 1
        path = found[0]

    raw = path.read_bytes()
    newline = detect_newline(raw)
    text = raw.decode("utf-8").replace("\r\n", "\n")

    problems: list[str] = []
    skipped: list[str] = []
    applied: list[str] = []

    for label, old, new in EDITS:
        if old == new:
            continue
        if new in text:
            skipped.append(label)
            continue
        count = text.count(old)
        if count != 1:
            problems.append(f"{label}: find-text matches {count} times (expected 1)")
            continue
        text = text.replace(old, new, 1)
        applied.append(label)

    print(f"File: {path}")
    for label in applied:
        print(f"  + {label}")
    for label in skipped:
        print(f"  = already applied: {label}")
    for message in problems:
        print(f"  ! {message}")

    if problems:
        print("Nothing written.")
        return 1
    if args.dry_run:
        print(f"Dry run: {len(applied)} edit(s) would be applied, {len(skipped)} already in place.")
        return 0
    if not applied:
        print("Nothing to do.")
        return 0

    path.write_bytes(text.replace("\n", newline).encode("utf-8"))
    print(f"Written: {len(applied)} edit(s) applied, {len(skipped)} already in place.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
