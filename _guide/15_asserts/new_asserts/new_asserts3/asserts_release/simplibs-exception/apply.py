"""Balíček pro simplibs-exception: audit testing nástrojů (dávka 1).

    python apply.py <cesta k repozitáři simplibs-exception> [--dry-run]

Co udělá
    1. Přepíše 10 souborů v src/simplibs/exception/testing/ (asserty, bulk_test) a přidá 3 nové testovací soubory.
    2. Upraví 3 README ve složce docs/testing/ (krátké věty k novému chování).
    3. Přidá položku do CHANGELOG.md a zvýší verzi v pyproject.toml.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _engine import Engine  # noqa: E402

# --- nastavení vydání (upravte, pokud chcete jinou verzi nebo datum) ---------------------------
OLD_VERSION = "1.1.4"
NEW_VERSION = "1.1.5"
RELEASE_DATE = "2026-11-17"
# -----------------------------------------------------------------------------------------------

CHANGELOG_ENTRY = f"""
## [{NEW_VERSION}] - {RELEASE_DATE}

### 🐛 Fixed

* **`assert_function_raises` in `verbose=True`**: a function that raised nothing ended in a confusing
  error from an empty `pytest.raises` context. It now stops with a clear `[Framework Guard]` message
  that names the called arguments.
* **`exceptions_bulk_test` tuple items without parameters**: `(ExceptionClass, func)` could never pass,
  because the missing parameters were handed over as `UNSET`, which `process_params` always rejected.
  It now calls the function without arguments. The documented example with `{{"strict": True}}` is
  corrected to `Kwargs(strict=True)` (a plain `dict` is a positional value). A callable without
  `__name__` (a `partial`, an instance) no longer fails when the test name is built.
* **`assert_class_inheritance`**: passing something that is not a class raised `TypeError` from
  `issubclass`; it is now a failed check with a message.

### 🔄 Changed

* **Failure messages**: the plain `assert` statements of the testing package carried no message, and
  pytest does not rewrite asserts of an installed package, so they failed with an empty text. Every
  such failure now names the field, the expected value and the actual value (`compare_strings`,
  `compare_values`, `assert_exception_fields`, `assert_function_callable`, `assert_function_raises`,
  `assert_class_inheritance`, `assert_class_interface`). `compare_strings` and `compare_values` take an
  optional keyword-only `field=` for the message; existing calls are unaffected.

### 📋 Improved

* **Tests**: new tests for the no-exception guard, tuple items of `exceptions_bulk_test` and the failure
  messages.
* **Documentation**: corrected design notes (a local variable that shadowed the `expected` parameter, a
  reference to the non-existent `generate_bulk_tests`, a leftover non-English word, the constructor
  docstring) and short notes in the testing READMEs.
"""

FUNCTIONS_OLD = "* That the exception is safely intercepted using a native `pytest.raises` guard.\n"
FUNCTIONS_NEW = FUNCTIONS_OLD + (
    "* That a call raising nothing is reported at once by a clear `[Framework Guard]` message naming the called\n"
    "arguments (with `verbose=True` the failed subtest is recorded first).\n"
)

BULK_OLD = "with deep field assertions disabled.\n"
BULK_NEW = BULK_OLD + (
    "Without parameters, `(ExceptionClass, func)`, the function is called with no arguments; a trailing `Kwargs`\n"
    "is expanded into keyword arguments (a plain `dict` is a positional value). A tuple item always runs with\n"
    "`deep_check=False`: the `deep_check` of the bulk test applies to naked exception classes and to `FuncCase`.\n"
    "The callable needs no `__name__` (a `partial` or an instance is named by its type).\n"
)

FIELDS_OLD = "* Maintains a clean, deterministic execution path.\n"
FIELDS_NEW = FIELDS_OLD + (
    "* Reports every failure with the field name, the expected and the actual value (the optional keyword-only\n"
    "`field=` of `compare_strings` and `compare_values`), because a plain `assert` in an installed package\n"
    "would fail with an empty message.\n"
)

if __name__ == "__main__":
    e = Engine("simplibs-exception", Path(__file__).resolve().parent)

    e.copy_files()

    e.edit("docs/testing/asserts/README_ASSERTS_FUNCTIONS.md", FUNCTIONS_OLD, FUNCTIONS_NEW, label="no-exception guard")
    e.edit("docs/testing/orchestrators/README_BULK_TEST.md", BULK_OLD, BULK_NEW, label="tuple items")
    e.edit("docs/testing/asserts/README_ASSERTS_FIELDS.md", FIELDS_OLD, FIELDS_NEW, label="failure messages")

    e.bump_version(OLD_VERSION, NEW_VERSION)
    e.changelog(NEW_VERSION, CHANGELOG_ENTRY)

    e.finish()
