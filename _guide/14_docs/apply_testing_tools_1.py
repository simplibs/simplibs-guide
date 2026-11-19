#!/usr/bin/env python3
"""Batch 1: corrections of the existing cards in section_testing_tools.md.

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


# ---------------------------------------------------------------- status
edit(
    "status line: Confirmed by",
    r'''Described from their code, READMEs and real tests; a tool marked *unused so far* has no test in the material.''',
    r'''Described from their code, READMEs and real tests; each card has a *Confirmed by* line saying what it rests on, and a tool marked *unused so far* has no test in the material.''',
)

# ------------------------------------------------------ the shared contract
edit(
    "shared contract: facade and verbose",
    r'''* **A facade over small asserts.** One call runs a fixed sequence of focused checks; the first failing check stops it.''',
    r'''* **A facade over small asserts.** One call runs a fixed sequence of focused checks. With `verbose=False` the first failing check stops it; with `verbose=True` every check is its own subtest, so one run shows everything that is wrong.''',
)

edit(
    "shared contract: verbose and intro",
    r'''* **`verbose` and `intro`.** `verbose=False` is our default ([C3](../README_GUIDE_TESTS.md#the-conventions)); `intro` prefixes the subtest
  names and is left alone in our tests, the tool derives a readable prefix itself (the rule's or action's class name,
  the profile's key).''',
    r'''* **`verbose` and `intro`.** Most tools default to `verbose=True`; our convention is to pass `verbose=False` in every call ([C3](../README_GUIDE_TESTS.md#the-conventions))
  and to switch to `True` for a moment when a contract fails and you want to see all of it. `intro` prefixes the subtest
  names and is left alone in our tests, the tool derives a readable prefix itself (the rule's or action's class name,
  the profile's key). One exception: when a test calls the same tool **twice**, the second call gets an `intro`, otherwise both calls
  produce identical subtest names and a failing report cannot say which one failed.''',
)

# ------------------------------------------------------ where the tools differ
edit(
    "differences table: new column, round_trip row",
    r'''| Tool | Cases are passed as | Constructor guard expects | `deep_check` default |
|---|---|---|---|
| `assert_exception_function` | `valid_params` / `invalid_params` (a `tuple` or `Kwargs`) | n/a | `True` |
| `assert_rule_contract` | `valid_values` / `invalid_values` | `ParamError` | `True` |
| `assert_action` | `valid_values` + `expected_outputs`, `invalid_values` | `ValidationError` (parameter `construction_exception_type`) | `True` |
| `assert_type_contract` | `valid_values` / `invalid_values` | delegates to the rule contract | n/a |
| `assert_validate_wrapper` | **one** `valid_value` and **one** `invalid_value` | n/a | no such option |
| `assert_pattern` | `matches` / `non_matches` / `finds` | n/a | no such option |
| `exceptions_bulk_test` | a list of items | per item | **`False`** (opposite of the function tool) |
| `assert_round_trip` | `value` (+ `annotation`) | n/a | no such option, and no `verbose` either |''',
    r'''| Tool | Cases are passed as | Constructor guard expects | `deep_check` default | A mistake in the call itself raises |
|---|---|---|---|---|
| `assert_exception_function` | `valid_params` / `invalid_params` (a `tuple` or `Kwargs`) | n/a | `True` | see [its guide](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md) |
| `assert_rule_contract` | `valid_values` / `invalid_values` | `ParamError` | `True` | `AssertionError`, before any check runs |
| `assert_action` | `valid_values` + `expected_outputs`, `invalid_values` | `ValidationError` (parameter `construction_exception_type`) | `True` | `ValueError` for contradictory options, `AssertionError` for a non-`Action` |
| `assert_type_contract` | `valid_values` / `invalid_values` | not checked (the tool passes no `rule_factory`) | `True` | no guard of its own |
| `assert_validate_wrapper` | **one** `valid_value` and **one** `invalid_value` | n/a | no such option | no guard of its own |
| `assert_pattern` | `matches` / `non_matches` / `finds` | n/a | no such option | `TypeError` |
| `exceptions_bulk_test` | a list of items | per item | **`False`** (opposite of the function tool) | `AssertionError` for an unsupported item |
| `assert_round_trip` | `value` (+ `annotation`) | n/a | no such option | no guard of its own |''',
)

edit(
    "differences table: note under it",
    r'''Never rely on a default when moving between tools; pass what you mean.''',
    r'''Never rely on a default when moving between tools; pass what you mean. The last column tells a failed contract from a wrongly written call: when
a test dies with one of these errors before any subtest runs, the call is wrong, not the code under test.''',
)

# ------------------------------------------------------------ assert_rule_contract
edit(
    "rule contract: Confirmed by",
    r'''* **Use when:** every rule. One call per rule replaces most of a hand-written test module.''',
    r'''* **Use when:** every rule. One call per rule replaces most of a hand-written test module.
* **Confirmed by:** real tests of the libraries; the example below is one of them.''',
)

edit(
    "rule contract: constructor guard and verbose",
    r'''* **The constructor guard** runs only when `rule_factory` and `invalid_init_params` are both given.''',
    r'''* **The constructor guard** runs only when `rule_factory` and `invalid_init_params` are both given. `invalid_init_params` without `rule_factory`, or together with `deep_check=False`, is a mistake of the test and fails at once with `AssertionError`, because the check would silently never run.
* **A long `invalid_values` table** is where `verbose=True` pays off while you fix it: one run shows every value that is wrong, not only the first.''',
)

# ---------------------------------------------------- assert_action, alias
edit(
    "action: Confirmed by",
    r'''* **Use when:** every action. The contract call is always **one function `test_<action>_contract`**.''',
    r'''* **Use when:** every action. The contract call is always **one function `test_<action>_contract`**.
* **Confirmed by:** the pilot of `simplibs-extractor-css`; the two examples below ran.''',
)

edit(
    "action: async and contradictory options",
    r'''* **An async action called synchronously must refuse**; the code checks it, the tool's README does not say so.''',
    r'''* **An async action called synchronously must refuse**; the tool checks it.
* **Contradictory options are a mistake of the test**, not a failed contract: `invalid_init_params` without `action_class`, `expected_outputs` without `valid_values` (or the reverse), or the type options and `invalid_init_params` together with `deep_check=False`. They raise `ValueError` before any check runs, because the check would silently never run.''',
)

edit(
    "action: preset chain and the type options",
    r'''* **A preset chain** (an instance, not a class) is checked with `deep_check=False`, because there is no class to construct.''',
    r'''* **A preset chain** (an instance, not a class) is checked with `deep_check=False`, because there is no class to construct. Give it no `expected_input_type` or `expected_output_type` either: they need `deep_check` and would be refused.''',
)

edit(
    "alias: sample pair and async sample",
    r'''**`assert_action_alias(subtests, alias, canonical, sample_action=…, sample_input=…, expected_output=…)`** checks that an alias *is*
the canonical object (`alias is canonical`) and, with a sample, that it runs to the same result.''',
    r'''**`assert_action_alias(subtests, alias, canonical, sample_action=…, sample_input=…, expected_output=…)`** checks that an alias *is*
the canonical object (`alias is canonical`) and, with a sample, that it runs to the same result. `sample_action` and `expected_output` come as a pair
(one without the other is a `ValueError`); the sample action may be async, it is run for you. The two subtests are `test_alias_is_canonical` and `test_smoke_run`.''',
)

# ------------------------------------------------------------- assert_type_contract
edit(
    "type contract: Confirmed by",
    r'''* **Use when:** every annotation of the library.''',
    r'''* **Use when:** every annotation of the library.
* **Confirmed by:** `simplibs-types`; the examples below come from its tests.''',
)

edit(
    "type contract: what the integration probe checks",
    r'''(every valid value passes untouched, every invalid one raises `ValidationError`).''',
    r'''(every valid value is accepted by the decorated function, every invalid one raises `ValidationError`; the value that comes back is not compared with the one that went in).''',
)

edit(
    "type contract: expected_description and constructor guard",
    r'''A parametrized type is built inside the test (`two_item_list = list_length(2)`).''',
    r'''A parametrized type is built inside the test (`two_item_list = list_length(2)`).

**`expected_description`** pins the `describe()` text of the decomposed rule (it is passed on to `assert_rule_contract`). The constructor guard of the rules is **not** reached through this tool, because it passes no `rule_factory`; test it on the rule itself.''',
)

edit(
    "type contract: README links",
    r'''[README of the tool](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERT_TYPE_CONTRACT.md) ·
[README of the integration probe](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERT_TYPE_VALIDATE_CALL_INTEGRATION.md)''',
    r'''[README of the tool](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERTS_TYPE_CONTRACT.md) ·
[README of the integration probe](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION.md)''',
)

# ---------------------------------------------------------- assert_validate_wrapper
edit(
    "validate wrapper: what it checks",
    r'''* **Tests:** that a `validate_*` convenience function stays in step with the `*_rule` factory it wraps: every parameter of the
  factory is also on the wrapper, plus the four standard control parameters (`value_name`, `context`, `return_bool`, `return_value`); a valid value is
  accepted and returned with `return_value=True`; an invalid one gives `False` under `return_bool=True` and raises otherwise.''',
    r'''* **Tests:** that a `validate_*` convenience function stays in step with the `*_rule` factory it wraps, in both directions: every parameter of the
  factory is also on the wrapper, plus the four standard control parameters (`value_name`, `context`, `return_bool`, `return_value`), and the wrapper has
  nothing more (the value it validates and the control parameters do not count). A valid value is accepted and returned with `return_value=True`; an invalid
  one gives `False` under `return_bool=True` and otherwise raises `expected_exception_type` (default `ValidationError`).''',
)

edit(
    "validate wrapper: Confirmed by",
    r'''* **Use when:** a library has `validate_*` / `*_rule` pairs. It catches the drift where a parameter is added to one and forgotten on the other.''',
    r'''* **Use when:** a library has `validate_*` / `*_rule` pairs. It catches the drift where a parameter is added to one and forgotten on the other.
* **Confirmed by:** the tests of `simplibs-validate`, one per `validate_*` function.''',
)

edit(
    "validate wrapper: README link",
    r'''docs/testing/README_TESTING_ASSERTS_VALIDATE_WRAPPER.md)''',
    r'''docs/testing/README_ASSERTS_VALIDATE_WARPER.md)''',
)

# ------------------------------------------------------------------- assert_pattern
edit(
    "pattern: Confirmed by",
    r'''* **Use when:** every preset and every term built on `simplibs-regex`.''',
    r'''* **Use when:** every preset and every term built on `simplibs-regex`.
* **Confirmed by:** the code and the README of the tool.''',
)

edit(
    "pattern: lists and TypeError",
    r'''A folder of presets is one table and one parametrized test, with plain behavior tests beside it ([recipes](section_testing_recipes.md#beside-the-tool-the-tests-that-go-next-to-a-contract)).''',
    r'''A folder of presets is one table and one parametrized test, with plain behavior tests beside it ([recipes](section_testing_recipes.md#beside-the-tool-the-tests-that-go-next-to-a-contract)). **`matches` and `non_matches` are lists, never a bare string** (it would be read character by character); the tool refuses that, and any argument of the wrong type, with `TypeError`.''',
)

# ----------------------------------------------- exception class, bulk test
edit(
    "exceptions_bulk_test: unsupported item",
    r'''*Unused so far*; every library tests
  its raisers one by one.''',
    r'''*Unused so far*; every library tests
  its raisers one by one. An unsupported item fails as `AssertionError`.''',
)

# -------------------------------------------------------------- assert_profile
edit(
    "profile: verbose while fixing",
    r'''* **Beside the call**, three plain tests per profile, short and identical in shape:''',
    r'''* **A profile with many names and cases** is where `verbose=True` pays off while you fix it: one run lists every name and case that is wrong.
* **Beside the call**, three plain tests per profile, short and identical in shape:''',
)

# ------------------------------------------------------------- assert_round_trip
edit(
    "round trip: Confirmed by",
    r'''* **Use when:** every type a library registers with `register_type`, and every dataclass declared with aliases or exclusions.''',
    r'''* **Use when:** every type a library registers with `register_type`, and every dataclass declared with aliases or exclusions.
* **Confirmed by:** the code and the README of the tool.''',
)

edit(
    "round trip: shape",
    r'''* **A different shape:** no `verbose`, no `intro`, no `deep_check`; a failing check is a failed subtest with the message of the assertion or the card.''',
    r'''* **A different shape:** no `deep_check`; it has `strict` (as for `deserialize`). Every subtest name starts with `[annotation]` (or with `intro`), so two calls in one test stay apart.
  With `verbose=False` `subtests` may be `None` and the first failed check raises at once.''',
)

# ------------------------------------------------------------- open questions
edit(
    "open questions: replace the validate wrapper line",
    r'''* **`assert_validate_wrapper`** has the oldest shape: no `intro`, no `deep_check`, and it accepts any exception type when checking the failure.''',
    r'''* **A mistake in the call is reported four ways:** `ValueError` (actions), `AssertionError` (rules, `exceptions_bulk_test`), `TypeError` (regex) and not at all
  (validate wrapper, round trip). The last column of [Where the tools differ](#where-the-tools-differ) is the map; unifying it is a decision for the libraries, not for the guide.
* **`intro` does not mean the same everywhere:** it is put *before* the generated prefix in `assert_action` and `assert_validate_wrapper`, and it *replaces* it in
  `assert_rule_contract`, `assert_pattern` and `assert_round_trip`. Harmless while we leave it alone; it matters for the second call of one tool in one test.
* **Known limits of the object tools** (open in the libraries, so the guide describes them as they are): `assert_validate_method` takes `None` to mean "no valid
  value", so it cannot test a method for which `None` is valid; the type of `InnerValue` in `test_immutability` is misleading; and there are two different
  `assert_class_inheritance` (in `exception` and in `object`), so importing both under one name silently keeps the last.''',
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
