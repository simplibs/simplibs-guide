#!/usr/bin/env python3
"""apply_round6a_6.py: round 6, part a (edits 1 to 7 and 9 of the handover of the tests guide).

Run it AFTER apply_round6b_5.py. Each step is skipped when it is already done.

  1. Hub, C4: a refusal of `@validate_call` / `@validate_dataclass` is asserted by class only.
  2. Hub, "what is under test": rows for a rule instance built from operators, code that warns, registration into
     another library's registries.
  3. Hub: status (the pilot is done) and one new open question (the registry fixture reaches into a private module).
  4. Recipes: new section "Warnings".
  5. Recipes: new section "Offsets and spans".
  6. Recipes, "what to cover": rows for a rule instance from operators, a function that warns, add-on registration.
  7. Recipes, "Beside the tool": the seeded sample set is a session fixture (block F of conftest).
  9. Tools catalog, `assert_rule_contract`: for a Rule class; an instance built from operators gets a behavior table.

NOT here (they need files from the pilot): edits 8, 10 and 11 and the DOMAINS skeleton of test_public_api.

Rules it keeps:
  * Every text to be replaced must be found exactly once (or be already replaced). Nothing is written
    until every check passes.
  * --dry-run only reports.
  * Line endings are kept: only the bytes of the replaced text change.

Usage (from the root of simplibs-guide, where the docs/ folder is):
    python apply_round6a_6.py --dry-run
    python apply_round6a_6.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

HUB = "docs/tests/README_GUIDE_TESTS.md"
RECIPES = "docs/tests/sections/section_testing_recipes.md"
TOOLS = "docs/tests/sections/section_testing_tools.md"

_FOOTER = "\n[\u25b2 Back to top](#-table-of-contents)\n\n---\n\n"

_SECTION_WARNINGS = '''## Warnings

A function that **warns** (on damaged input, on a deprecated spelling) is tested with plain `pytest`: one test for the warning that must come,
one for the input that must stay quiet, and one for a loop where the noise is not wanted.

```python
def test_damaged_input_warns() -> None:
    with pytest.warns(UserWarning, match="not closed"):
        outline("a { b: c")


def test_clean_input_does_not_warn() -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        outline("a { b: c }")


def test_damaged_samples_are_handled_quietly(samples) -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for text in samples:
            assert outline(text) is not None, repr(text)
```

* **A warning that must come:** `pytest.warns(UserWarning, match=...)`. `match` is searched in the message, so a **distinctive fragment** is enough: pin *which* warning came, not its whole sentence (the same restraint as for errors, C4).
* **No warning at all:** `simplefilter("error")` inside `warnings.catch_warnings()` turns every warning into an exception, so the test fails on the first one.
* **Silence inside a loop:** hundreds of damaged inputs would print hundreds of warnings; `simplefilter("ignore")` inside `catch_warnings()` keeps the run readable and restores the filters when the block ends.
* **Count and order:** `warnings.catch_warnings(record=True)` with `simplefilter("always")` gives a list; assert its length and the category of each item, in order.
* **The stack level is not pinned:** which line a warning points at moves with every refactor and says nothing about the behavior.

*Why:* a warning is behavior the user sees, and "damaged input is survived and reported" is two facts that need two tests: the warning, and the result that still comes back.
'''

_SECTION_OFFSETS = '''## Offsets and spans

Code that returns **positions** (a start and an end, a line and a column) is tested through **the text the positions cut out**, not through numbers counted by hand:

```python
def test_the_comment_span_cuts_out_the_comment() -> None:
    text = "a { b: c } /* x */"
    span = find_comment(text)
    assert text[span.start:span.end] == "/* x */"
```

* **Assert the slice.** `text[start:end] == "/* x */"` reads as the expectation itself; `(11, 18)` has to be counted again after every edit of the text.
* **A few numbers as anchors**, only where the number is the behavior: the first position is `0`, an empty result has `start == end`, the last span ends at `len(text)`.
* **A table of `(text, the slice that must come out)`** with `parametrize` covers the cases without a single hand-counted number.

*Why:* in the pilot about fifteen expectations were wrong because of hand counting and none because of the code. A miscounted number costs a failing run and a round of work; a slice cannot be miscounted.
'''

_ROWS_RECIPES = (
    "| **Rule instance built from rule classes and operators** | plain | A behavior table (value, expected result) instead of a contract tool, "
    "and a differential test that the instance agrees with the union of its parts over a seeded sample set. |\n"
    "| **Function that warns on damaged input** | plain | The warning for damaged input, no warning for clean input, and the result that still comes back "
    "([Warnings](#warnings)). |\n"
    "| **Add-on registration** (`register_all`) | plain | It returns the registered keys, registers them, is idempotent and replaces by default; a conflict raises "
    "the error with the right `error_name`; the entry-point test skips with a reason when the package is not installed; "
    "the registry fixture isolates every test ([Environment](#environment-and-global-state)). |\n"
)

_ROWS_HUB = (
    "| **Rule instance built from rule classes and operators** | plain `pytest`: a behavior table, no contract tool | "
    "[section_testing_recipes](sections/section_testing_recipes.md#what-to-cover-per-kind-of-code) |\n"
    "| **Code that warns** | plain `pytest` (`pytest.warns`) | [Warnings](sections/section_testing_recipes.md#warnings) |\n"
    "| **Registration into another library's registries** | plain `pytest` with an isolating fixture | "
    "[Environment and global state](sections/section_testing_recipes.md#environment-and-global-state) |\n"
)

_ANYTHING_ELSE = (
    "| **Anything else** (constants, patterns, helpers, classes, builders, switches, context managers) | plain `pytest` |"
)

_RULE_CARD_ANCHOR = (
    "  written with [`assert_exception_function`](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md).\n"
    "\n"
    "```python\n"
    "def test_is_empty_dir_contract(subtests, tmp_path) -> None:\n"
)

EDITS: dict[str, list[tuple[str, str]]] = {
    HUB: [
        (
            "Never the message text. | `error_name` is the only thing",
            "Never the message text. A refusal produced by `@validate_call` or `@validate_dataclass` is asserted by **class only** "
            "(`ValidationError`): its card belongs to the validate library and is pinned there. | `error_name` is the only thing",
        ),
        (_ANYTHING_ELSE, _ROWS_HUB + _ANYTHING_ELSE),
        (
            "Status: \u2705 **complete**. Piloting on a library without tests is next; what it shows is added here.",
            "Status: \u2705 **complete**. The pilot on `simplibs-extractor-css` is done (66 files from this guide, a brief and the code; "
            "763 tests passed on the first run, coverage 99.86 %, the one missing branch closed by one more test); what it showed is added here. "
            "A second pilot, from the guide alone, is next.",
        ),
        (
            "* **Tests of the `tools` kind** (functions and decorators outside a class) are not covered yet.\n",
            "* **Tests of the `tools` kind** (functions and decorators outside a class) are not covered yet.\n"
            "* **The registry fixture reaches into a private module of another library** (`simplibs.extractor.registry._helpers`); "
            "that library should be asked for a public test helper.\n",
        ),
    ],
    RECIPES: [
        (
            "Status: \U0001f7e1 **round 4**. Written from the suites of `text`, `path`, `file`, `extractor`, `regex`, `types`, `validate` and `logger`.",
            "Status: \U0001f7e1 **round 5**. Written from the suites of `text`, `path`, `file`, `extractor`, `regex`, `types`, `validate` and `logger`, "
            "and from the pilot on `extractor-css`.",
        ),
        (
            "* [Beside the tool: the tests that go next to a contract](#beside-the-tool-the-tests-that-go-next-to-a-contract)\n",
            "* [Beside the tool: the tests that go next to a contract](#beside-the-tool-the-tests-that-go-next-to-a-contract)\n"
            "* [Warnings](#warnings)\n"
            "* [Offsets and spans](#offsets-and-spans)\n",
        ),
        (
            "| **Global switch / settings** | plain |",
            _ROWS_RECIPES + "| **Global switch / settings** | plain |",
        ),
        (
            "Seed it (`random.Random(31)`) and print the failing input (`repr(text)`).\n",
            "Seed it (`random.Random(31)`) and print the failing input (`repr(text)`).\n"
            "* **The seeded sample set** is a **session fixture in `conftest.py`** (block F) when several files use it; "
            "a fixture used by one file stays in that file (the registry fixture lives in `test_register_all.py`).\n",
        ),
        (
            "## Environment and global state\n",
            _SECTION_WARNINGS + _FOOTER + _SECTION_OFFSETS + _FOOTER + "## Environment and global state\n",
        ),
    ],
    TOOLS: [
        (
            "* **Tests:** a `Rule` subclass. Six checks in a fixed order:",
            "* **Tests:** a `Rule` **class** (a subclass of `Rule`). Six checks in a fixed order:",
        ),
        (
            _RULE_CARD_ANCHOR,
            "  written with [`assert_exception_function`](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md).\n"
            "* **Not for:** an **instance** composed from rule classes with operators; it has no class of its own to pin, so it gets a behavior table "
            "(value, expected result) and, beside it, a check that it agrees with its parts "
            "([recipes](section_testing_recipes.md#what-to-cover-per-kind-of-code)).\n"
            "\n"
            "```python\n"
            "def test_is_empty_dir_contract(subtests, tmp_path) -> None:\n",
        ),
    ],
}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="folder that contains docs/ (default: the current one)")
    ap.add_argument("--dry-run", action="store_true", help="only report, write nothing")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if not (root / "docs").is_dir():
        print(f"ERROR: there is no docs/ folder in {root}", file=sys.stderr)
        return 2

    problems: list[str] = []
    new_texts: dict[str, str] = {}
    report: list[str] = []

    for rel, edits in EDITS.items():
        path = root / rel
        if not path.exists():
            problems.append(f"{rel} does not exist")
            continue
        text = path.read_bytes().decode("utf-8")
        eol = "\r\n" if "\r\n" in text else "\n"
        original = text
        done = skipped = 0

        for old, new in edits:
            old, new = old.replace("\n", eol), new.replace("\n", eol)
            found = text.count(old)
            if new and new in text and (old in new or found == 0):
                skipped += 1
            elif found == 1:
                text = text.replace(old, new)
                done += 1
            else:
                problems.append(f"{rel}: '{old[:70]}' found {found}x (expected 1)")

        if text != original:
            new_texts[rel] = text
        report.append(f"  * {rel}: {done} done, {skipped} already in place")

    if problems:
        print("Nothing was written. Problems:")
        for x in problems:
            print("  -", x)
        return 1

    print("Changes:" if new_texts else "Nothing to do: everything is already in place.")
    for line in report:
        print(line)

    if args.dry_run:
        print("\n--dry-run: nothing was written.")
        return 0

    for rel, text in new_texts.items():
        (root / rel).write_bytes(text.encode("utf-8"))
    if new_texts:
        print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
