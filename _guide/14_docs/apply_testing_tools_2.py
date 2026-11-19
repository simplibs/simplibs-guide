#!/usr/bin/env python3
"""Batch 2: blades, the object family and two more rows in section_testing_tools.md.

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


# ------------------------------------------------------ where the tools differ
edit(
    "table: bulk test cell",
    r"""| `AssertionError` for an unsupported item |""",
    r"""| `AssertionError` for an unsupported item, inside a subtest |""",
)

edit(
    "table: profile and object rows",
    r"""| `assert_round_trip` | `value` (+ `annotation`) | n/a | no such option | no guard of its own |""",
    r"""| `assert_round_trip` | `value` (+ `annotation`) | n/a | no such option | no guard of its own |
| `assert_profile` | `included` / `excluded` (paths) and `step_cases` (text in, text out) | n/a | no such option | `AssertionError`, always: also for a path in both lists |
| `assert_simple_object` | a class plus optional `test_*` values | n/a | `True` | no guard of its own; a failure arrives as `Failed` (`pytest.fail`), not as `AssertionError` |""",
)

# ------------------------------------------------------------ rule contract blades
edit(
    "rule contract: the six checks as blades",
    r"""* **A long `invalid_values` table** is where `verbose=True` pays off while you fix it: one run shows every value that is wrong, not only the first.""",
    r"""* **A long `invalid_values` table** is where `verbose=True` pays off while you fix it: one run shows every value that is wrong, not only the first.

The six checks are separate **blades** (in `testing/asserts/` of `simplibs-rules`) and can be called alone, but the contract call is the way; a blade alone is for a case the contract cannot express:

| Check | Blade | What it asserts | Call it alone when |
|---|---|---|---|
| 1 | `assert_rule_is_valid` | `is_valid()` and `rule(value)` return the literal `True` / `False` and never raise | never needed; it is in the contract |
| 2 | `assert_rule_validate` | `validate()` in its three modes (default, `return_value=True`, `return_bool=True`) | never needed; it is in the contract |
| 3 | `assert_rule_build_exception` | the card built for an invalid value: `label`, `context`, `value`, and with `deep_check` a non-empty `expected`, `problem`, `how_to_fix` | never needed; tune it through `sample_label`, `sample_context` and `check_value` of the contract |
| 4 | `assert_rule_describe` | `describe()` returns non-empty text and never raises; the exact text only with `expected_description` | an instance with options whose text differs: the contract pins one text, so pin the others with one call each |
| 5 | `assert_rule_slots` | the instance has no `__dict__` (the message names every class in the MRO without `__slots__`) | never needed; `check_slots=False` in the contract turns it off |
| 6 | `assert_rule_param_error` | the constructor refuses each `(args, kwargs)` pair with `ParamError` | a rule that can be built by more than one factory: one call per factory |""",
)

# ------------------------------------------------------------------- action blades
edit(
    "action: blades",
    r"""* **A preset chain** (an instance, not a class) is checked with `deep_check=False`, because there is no class to construct. Give it no `expected_input_type` or `expected_output_type` either: they need `deep_check` and would be refused.""",
    r"""* **A preset chain** (an instance, not a class) is checked with `deep_check=False`, because there is no class to construct. Give it no `expected_input_type` or `expected_output_type` either: they need `deep_check` and would be refused.
* **Three blades** run inside the contract and can be called alone: `assert_action_construction` (the constructor's refusals; needs `action_class` and `invalid_init_params`), `assert_action_output` (valid values give the expected outputs; `is_async`) and `assert_action_raises` (invalid values raise; `is_async`). Alone they are for an action whose output cannot be pinned (a time, a random value): `assert_action` requires `expected_outputs`, so such an action gets `assert_action_raises` and `assert_action_construction` plus a plain test for the output.""",
)

# ------------------------------------------------------- exceptions_bulk_test
edit(
    "exceptions_bulk_test: how an unsupported item is reported",
    r"""An unsupported item fails as `AssertionError`.""",
    r"""An unsupported item is an `AssertionError` raised inside a subtest named `unknown_item`: with `verbose=True` the run goes on, with `verbose=False` it stops.""",
)

# --------------------------------------------------------------- profile
edit(
    "profile: blades",
    r"""* **A profile with many names and cases** is where `verbose=True` pays off while you fix it: one run lists every name and case that is wrong.""",
    r"""* **A profile with many names and cases** is where `verbose=True` pays off while you fix it: one run lists every name and case that is wrong.
* **Three blades** stand behind the call (from `simplibs.extractor.testing.asserts`): `assert_profile_identity` (key, one-line description, output name; always runs), `assert_profile_selection` (which paths the include and exclude rules take; runs when `included` or `excluded` is given) and `assert_profile_steps` (what the steps do to a text, per suffix; runs when `step_cases`, `unchanged_suffixes` or `cover_all_suffixes` is given). A blade with no data is skipped, so you rarely need one alone; the useful case is `assert_profile_selection` for a family of profiles that share one rule, with one table of paths checked against each.""",
)

edit(
    "profile: blank line before the rule (it made the line above a heading)",
    r"""[▲ Back to top](#-table-of-contents)
---

## The object family""",
    r"""[▲ Back to top](#-table-of-contents)

---

## The object family""",
)

# ------------------------------------------------------------ object family
edit(
    "object: returns the instance",
    r"""mutability, and, with `deep_check`, mixin injection and the internal hooks. Phases: shallow, then the parameters you pass, then deep.""",
    r"""mutability, and, with `deep_check`, mixin injection and the internal hooks. Phases: shallow, then the parameters you pass, then deep.
  It returns the instance it created; when the instance cannot be created it returns `None` and stops, so you get one failure, not a chain of them.""",
)

edit(
    "object: bulk_test and an unsupported item",
    r"""`ObjectCase` / `MixinCase`. An unsupported item **fails at once**.""",
    r"""`ObjectCase` / `MixinCase`. An unsupported item raises `AssertionError` **outside any subtest** and ends the whole run.""",
)

edit(
    "object: Confirmed by",
    r"""* **Use when:** a library's types are `SimpleConstant` / `SimpleObject` blueprints or mixins. So far the `logger` is the only library that does.""",
    r"""* **Use when:** a library's types are `SimpleConstant` / `SimpleObject` blueprints or mixins. So far the `logger` is the only library that does.
* **Confirmed by:** the code and the READMEs; real tests exist only in `simplibs-logger`.""",
)

edit(
    "object: watch for",
    r"""Do not confuse `bulk_test` of the object package with `exceptions_bulk_test`; they are different packages with different items.""",
    r"""Watch for:

* **`test_immutability` needs a value that is valid for the class and different from the current one.** The tool checks that first (subtest `new_value_is_acceptable`); before, any exception counted as "refused", so a bad value passed without proving anything. Give a plain value: an `InnerValue` is assigned as it is, not unwrapped, although the parameter is typed `Any | InnerValue`.
* **`test_value_change` is shown in detail only in the first phase that runs it** (with `verbose=True`); later phases fold it into their own subtest. The verdict is the same, the report shorter.
* **A class whose value may be `None` cannot pass the check of `_validate` under `deep_check`**, because the tool takes `None` as "never valid". Use `deep_check=False` and test `_validate` beside it by hand.
* **A failure arrives as `Failed` (`pytest.fail`), not as `AssertionError`;** only `bulk_test` raises `AssertionError`.
* **Two names to watch:** `assert_class_inheritance` exists in both `simplibs.object.testing` and `simplibs.exception.testing` with a different meaning (importing both under one name silently keeps the last), and `import simplibs.object.testing.assert_simple_object as x` gives the function, not the module.

Do not confuse `bulk_test` of the object package with `exceptions_bulk_test`; they are different packages with different items (`exceptions_bulk_test` reports an unsupported item as a subtest and goes on).""",
)

# -------------------------------------------------------------- open questions
edit(
    "open questions: intro in the object tools",
    r"""Harmless while we leave it alone; it matters for the second call of one tool in one test.""",
    r"""In the object tools it is joined straight to the sub-prefix (`{intro}{subintro}…`), and `bulk_test` builds it as `object_Name::`. Harmless while we leave it alone; it matters for the second call of one tool in one test.""",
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
