#!/usr/bin/env python3
"""apply_round6c_7.py: round 6, part c (edits 8, 10, 11 and the DOMAINS skeleton of edit 14), from the pilot files.

Run it AFTER apply_round6a_6.py. Each step is skipped when it is already done.

  8. Recipes, `test_public_api.py`: the DOMAINS table (the `__all__` of sub-packages) and the identity of a root name with
     the object of its sub-package, with the pilot's own code.
  10. Tools catalog, `assert_action`: the real examples of an action with options (`invalid_init_params`) and of a preset
      chain (`deep_check=False`), from the pilot. Recipes, "Beside the tool": a companion test for the options.
  11. Tools catalog, `assert_profile`: the "unused so far" card is replaced by a real example (a CSS profile).
  14. tests/templates/test_public_api.py.tmpl: the DOMAINS skeleton, the identity table ORIGINS and their two tests;
      the comment that sent the identity checks to the sub-package's tests is corrected (the pilot checks them here).

Rules it keeps:
  * Every text to be replaced must be found exactly once (or be already replaced). Nothing is written
    until every check passes.
  * --dry-run only reports.
  * Line endings are kept: only the bytes of the replaced text change.

Usage (from the root of simplibs-guide, where the docs/ folder is):
    python apply_round6c_7.py --dry-run
    python apply_round6c_7.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

RECIPES = "docs/tests/sections/section_testing_recipes.md"
TOOLS = "docs/tests/sections/section_testing_tools.md"
TEMPLATE = "docs/tests/templates/test_public_api.py.tmpl"

# ---------------------------------------------------------------------------------------------- recipes
_RECIPES_DOMAINS_BULLET = (
    "* a sub-package that has an `__all__` of its own gets a **`DOMAINS` table** written out by hand (sub-package, its names) and one parametrized test: "
    "its `__all__` equals the table, has no duplicates, and every listed name can be read from it;\n"
)

_RECIPES_DOMAINS_EXAMPLE = r'''The `DOMAINS` table and the identity of a root name with the object of its sub-package, from `simplibs-extractor-css` (confirmed by a run; two of its four
domains shown, docstrings dropped):

```python
# The sub-packages that have an `__all__` of their own, written out by hand.
DOMAINS: dict[str, set[str]] = {
    "actions": {"CssOutline", "RemoveCssImports", "StripCssComments"},
    "presets": {"CSS_LINE_CLEAN", "CSS_LINE_NO_IMPORTS", "CSS_LINE_OUTLINE", "CSS_PLAIN_CLEAN", "CSS_PLAIN_NO_IMPORTS", "CSS_PLAIN_OUTLINE"},
}


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


def test_register_all_is_the_very_function_of_the_plugin_package() -> None:
    plugin = importlib.import_module(f"simplibs.{PACKAGE_NAME}.plugin")
    assert package.register_all is plugin.register_all
```

'''

_RECIPES_FILE_NAMED = (
    "The file is named `test_public_api.py` in every library and starts from [the template](../templates/test_public_api.py.tmpl).\n"
)

_RECIPES_OPTIONS_BULLET = (
    "* **Options reach the function:** an action with options gets a plain test that each option is handed on, "
    "for example `CssOutline(line_comments=True, max_depth=1)(text) == \".a\\n\"`, "
    "a text where the options change the result.\n"
)
_RECIPES_NO_STATE = '* **"Holds no state"**: one shared instance used again gives the same result.\n'

# ---------------------------------------------------------------------------------------------- tools
_TOOLS_ACTION_EXAMPLE = r'''From `simplibs-extractor-css` (confirmed by a run, docstrings dropped), an action **with options** and a **preset chain**:

```python
def test_css_outline_contract(subtests) -> None:
    assert_action(
        subtests,
        CssOutline(),
        valid_values=SAMPLES,
        expected_outputs=[".a\n  .b\n", "", ""],
        invalid_values=[5, None, b"x"],
        expected_exception_type=ValidationError,
        expected_input_type=str,
        expected_output_type=str,
        action_class=CssOutline,
        invalid_init_params=[((), {"max_depth": 0}), ((), {"max_depth": -1}), ((), {"line_comments": 5})],
        verbose=False,
    )


def test_css_line_clean_contract(subtests) -> None:
    assert_action(
        subtests,
        CSS_LINE_CLEAN,
        valid_values=SAMPLES,
        expected_outputs=["@use 'a';\n.a { color: red; }\n\n.b { margin: 0 auto; }\n", ".a{}\n", ""],
        invalid_values=[5, None, b"x"],
        expected_exception_type=ValidationError,
        deep_check=False,
        verbose=False,
    )
```

* **`invalid_init_params`** is a list of `(args, kwargs)` pairs, one per refused construction: here two depths out of range and a flag that is not a bool.
* **A preset chain** has no class to construct, so it passes `deep_check=False` and no `action_class`.
* **An action with options** gets one more plain test beside the contract: that each option reaches the function ([recipes](section_testing_recipes.md#beside-the-tool-the-tests-that-go-next-to-a-contract)).

'''

_TOOLS_ALIAS_ANCHOR = "**`assert_action_alias(subtests, alias, canonical"

_TOOLS_PROFILE_OLD = (
    "* **Tests:** a `Profile` of `simplibs-extractor` from data (key, output name, format, which files it takes, what its steps do to a text).\n"
    "  *Unused so far* outside its own tests, and the tool has no README yet; a card is added when a profile test exists.\n"
)

_TOOLS_PROFILE_NEW = r'''* **Tests:** a `Profile` of `simplibs-extractor` from data: its key, output name and description, which files it takes and which it refuses, and what its steps do to a text for each suffix.
* **Use when:** every profile. The contract call is **one function `test_<profile>_contract`**, with plain tests beside it for what the data cannot say ([below](#assert_profile)).
  Confirmed by the pilot: three profiles of `simplibs-extractor-css`, all passed. The tool has no README of its own yet; the call below is the confirmed shape.

```python
def test_css_code_clean_contract(subtests) -> None:
    assert_profile(
        subtests,
        CSS_CODE_CLEAN,
        expected_key="css/code-clean",
        expected_output_name="css_code_clean.md",
        expected_description="Stylesheets without comments and extra blank lines (imports stay)",
        included=("style.css", "src/a.scss", "styles/theme/b.less", "THEME.CSS", "node_modules/pkg/a.css", "dist/app.min.css"),
        excluded=("readme.md", "a.js", ".hidden.css", "src/.hidden.scss", "noext", "a.css.bak", "a.sass", ".css"),
        step_cases={
            ".css": [("/* c */\n.a{b:c} // keep\n\n\n.d{}\n", ".a{b:c} // keep\n\n.d{}\n")],
            ".scss": [("// c\n.a{b:c} // gone\n\n\n.d{}\n", ".a{b:c}\n\n.d{}\n")],
        },
        unchanged_suffixes=(".txt", ".sass", ".js"),
        cover_all_suffixes=True,
        verbose=False,
    )
```

* **`included` and `excluded`** are file names. A good set mixes the plain cases (a name, a nested path, an upper-case suffix) with the edge ones (a dot file, no extension, a doubled suffix such as `a.css.bak`, a bare `.css`).
* **`step_cases`** maps a suffix to pairs of *text in, text out*; **`unchanged_suffixes`** lists the suffixes whose text must come out as it went in. A profile **without steps** passes only `unchanged_suffixes` (and `steps is None` is asserted beside it).
* **Beside the call**, three plain tests per profile, short and identical in shape: the profile takes the library's base rule (`CSS_CODE_CLEAN.include is CSS_BASE`), it leaves nothing out (`exclude is None`), and each suffix uses the expected preset (`CSS_CODE_CLEAN.steps[".css"] is CSS_PLAIN_CLEAN`).
'''

# ---------------------------------------------------------------------------------------------- the template
_TEMPLATE_OLD_FIELDS = (
    "# Fill in to check that the names are of the right kind (callable, class); `is`-identity with the sub-package is checked in the tests of that sub-package.\n"
    "CALLABLES: tuple[str, ...] = ()\n"
    "CLASSES: tuple[str, ...] = ()\n"
)

_TEMPLATE_NEW_FIELDS = '''# Fill in to check that the names are of the right kind (callable, class).
CALLABLES: tuple[str, ...] = ()
CLASSES: tuple[str, ...] = ()

# TODO(simplibs): The sub-packages that have an `__all__` of their own, written out by hand (leave it empty if none has one).
DOMAINS: dict[str, set[str]] = {}  # e.g. {"actions": {"ActionA", "ActionB"}}

# TODO(simplibs): The names of the root that are the very objects of a sub-package: the name and the sub-package it comes from.
ORIGINS: dict[str, str] = {}  # e.g. {"function_a": "logic", "register_all": "plugin"}
'''

_TEMPLATE_ANCHOR_TEST = "def test_the_package_is_marked_as_typed() -> None:\n"

_TEMPLATE_NEW_TESTS = '''@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


'''

EDITS: dict[str, list[tuple[str, str]]] = {
    RECIPES: [
        (
            "* the documented values of the root's constants;\n",
            _RECIPES_DOMAINS_BULLET + "* the documented values of the root's constants;\n",
        ),
        (_RECIPES_FILE_NAMED, _RECIPES_DOMAINS_EXAMPLE + _RECIPES_FILE_NAMED),
        (_RECIPES_NO_STATE, _RECIPES_NO_STATE + _RECIPES_OPTIONS_BULLET),
    ],
    TOOLS: [
        (_TOOLS_ALIAS_ANCHOR, _TOOLS_ACTION_EXAMPLE + _TOOLS_ALIAS_ANCHOR),
        (_TOOLS_PROFILE_OLD, _TOOLS_PROFILE_NEW),
    ],
    TEMPLATE: [
        (_TEMPLATE_OLD_FIELDS, _TEMPLATE_NEW_FIELDS),
        (_TEMPLATE_ANCHOR_TEST, _TEMPLATE_NEW_TESTS + _TEMPLATE_ANCHOR_TEST),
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
