"""Balíček pro simplibs-validate: audit testing nástrojů (dávka 3).

    python apply.py <cesta k repozitáři simplibs-validate> [--dry-run]

Co udělá
    1. Přepíše assert_type_contract.py a assert_validate_wrapper.py a přidá 2 nové testovací soubory.
    2. Upraví testing README (wrapper: třetí kontrola, typ výjimky, intro; type contract: expected_description).
    3. Přidá položku do CHANGELOG.md a zvýší verzi v pyproject.toml.

Po aplikaci spusťte `pytest` v tomto repozitáři. Nejdůležitější je 8 testů v tests/validators/: volají
assert_validate_wrapper, který je teď přísnější (parametr navíc na wrapperu, přesný typ výjimky).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _engine import Engine  # noqa: E402

# --- nastavení vydání ---------------------------------------------------------------------------
OLD_VERSION = "0.4.1"
NEW_VERSION = "0.4.2"
RELEASE_DATE = "2026-11-18"
# -------------------------------------------------------------------------------------------------

CHANGELOG_ENTRY = f"""
## [{NEW_VERSION}] - {RELEASE_DATE}

### 🔄 Changed

* **`assert_validate_wrapper` checks drift in both directions.** Until now it caught a parameter of
  the `*_rule` factory that is missing on the `validate_*` wrapper. The reverse, a parameter added to
  the wrapper and forgotten on the factory, passed unnoticed. A new subtest `signature_no_extra_params`
  reports it. The first parameter of the wrapper (the validated value) and `*args` / `**kwargs` are
  not counted.
* **`assert_validate_wrapper` checks the exception type.** An invalid value must raise an instance of
  the new `expected_exception_type` (default `ValidationError`), not just any exception, so a wrapper
  that fails with a native `TypeError` is caught. A wrapper that raises something else on purpose
  passes the expected type explicitly.
* **Failure messages**: the plain `assert` statements of `assert_validate_wrapper` now say what was
  expected. pytest does not rewrite the asserts of an installed package, so they failed with an empty
  text.

### ✨ Added

* **`assert_validate_wrapper(intro=...)`**: an optional prefix placed before the generated
  `[validate_func name] ` prefix of the subtest names (the old names are kept when it is empty).
* **`assert_type_contract(expected_description=...)`**: pins the text of `describe()` of the decomposed
  rule (passed on to `assert_rule_contract`). Without it only the generic contract is checked.

### 📋 Improved

* **Tests**: new tests for the drift check, the exception type, `intro` and `expected_description`.
"""

WRAP = "docs/testing/README_ASSERTS_VALIDATE_WARPER.md"
TYPE = "docs/testing/README_ASSERTS_TYPE_CONTRACT.md"

if __name__ == "__main__":
    e = Engine("simplibs-validate", Path(__file__).resolve().parent)
    e.copy_files()

    # --- wrapper README ---
    old = "   control parameters (`value_name`, `context`, `return_bool`, `return_value`).\n"
    e.edit(WRAP, old, old + (
        "   Nothing else may be on `validate_func`: a parameter added to the wrapper and forgotten on the\n"
        "   factory is drift too (the first parameter, the validated value, and `*args` / `**kwargs` are not counted).\n"
    ), label="pipeline: no extra params")

    old = "   and raises when it isn't.\n"
    e.edit(WRAP, old, (
        "   and raises when it isn't. The exception must be an instance of `expected_exception_type`\n"
        "   (`ValidationError` by default), not just any exception.\n"
    ), label="pipeline: exception type")

    old = "  Controls pytest subtest frame allocation for each individual check.\n"
    e.edit(WRAP, old, old + (
        "* **`expected_exception_type`** (`type[Exception]`):\n"
        "  Default: `ValidationError`.\n"
        "  The exception an invalid value must raise (checked with `isinstance`). Pass it explicitly when\n"
        "  the wrapper is meant to fail with something else.\n"
        "* **`intro`** (`str`):\n"
        "  Default: `\"\"`.\n"
        "  Prefix placed before the generated `[validate_func name] ` prefix of the subtest names.\n"
    ), label="params")

    old = "    sample_params: dict[str, Any] | None = None,\n    verbose: bool = True,\n) -> None:\n"
    e.edit(WRAP, old, (
        "    sample_params: dict[str, Any] | None = None,\n"
        "    expected_exception_type: type[Exception] = ValidationError,\n"
        "    verbose: bool = True,\n"
        "    intro: str = \"\",\n"
        ") -> None:\n"
    ), label="signature block")

    e.edit(WRAP, "checks two things:", "checks three things:", label="phase 1 count")
    old = "to exist on `rule_factory` itself.\n"
    e.edit(WRAP, old, (
        "to exist on `rule_factory` itself. Third, `validate_func` carries nothing beyond the factory's\n"
        "parameters, the control parameters and the value it validates (`signature_no_extra_params`).\n"
    ), label="phase 1 third check")

    # --- type contract README ---
    old = "Expected underlying exception class wrapped inside the `ValidationError`.\n"
    e.edit(TYPE, old, old + (
        "* **`expected_description`** (`str | None`): Default `None`. If given, `describe()` of the decomposed rule\n"
        "  must equal this text exactly (passed on to `assert_rule_contract`). Without it only the generic contract is checked.\n"
    ), label="expected_description param")

    old = "    expected_exception_type: type[Exception] | None = None,\n    sample_label: str = \"target_var\",\n"
    e.edit(TYPE, old, (
        "    expected_exception_type: type[Exception] | None = None,\n"
        "    expected_description: str | None = None,\n"
        "    sample_label: str = \"target_var\",\n"
    ), label="type signature block")

    e.bump_version(OLD_VERSION, NEW_VERSION)
    e.changelog(NEW_VERSION, CHANGELOG_ENTRY)
    e.finish()
