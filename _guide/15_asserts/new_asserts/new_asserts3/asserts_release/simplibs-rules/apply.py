"""Balíček pro simplibs-rules: audit testing nástrojů (dávka 2).

    python apply.py <cesta k repozitáři simplibs-rules> [--dry-run]

Co udělá
    1. Přepíše 3 soubory v src/simplibs/rules/testing/ (assert_rule_contract a dvě čepele) a přidá 1 testovací soubor.
    2. Upraví testing README (jedna věta o invalid_init_params + deep_check=False).
    3. Přidá položku do CHANGELOG.md a zvýší verzi v pyproject.toml.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _engine import Engine  # noqa: E402

# --- nastavení vydání ---------------------------------------------------------------------------
OLD_VERSION = "0.5.0"
NEW_VERSION = "0.5.1"
RELEASE_DATE = "2026-11-17"
# -------------------------------------------------------------------------------------------------

CHANGELOG_ENTRY = f"""
## [{NEW_VERSION}] - {RELEASE_DATE}

### 🐛 Fixed

* **`assert_rule_contract` no longer skips the constructor sweep silently with `deep_check=False`.**
  `invalid_init_params` together with `deep_check=False` was dropped without a word (the `ParamError`
  sweep runs only with `deep_check=True`), so a test looked green while checking nothing. It now fails
  with `AssertionError`, as the check for `invalid_init_params` without `rule_factory` already did.
* **Failure messages in `assert_rule_build_exception` and `assert_rule_validate`**: the checks of
  `expected`, `problem` and `how_to_fix`, and the `validate` mode checks, were plain `assert` statements
  without a message. pytest does not rewrite the asserts of an installed package, so they failed with an
  empty text. They now name the field or the mode and the actual value.

### 📋 Improved

* **Tests**: new tests for the `invalid_init_params` + `deep_check=False` guard.
"""

README = "docs/testing/README_TESTING_ASSERTS_RULE_CONTRACT.md"
OLD = "  Required together with `rule_factory`.\n"
NEW = OLD + (
    "  Passing it with `deep_check=False` is a mistake of the test and raises `AssertionError`:\n"
    "  the sweep would never run.\n"
)

if __name__ == "__main__":
    e = Engine("simplibs-rules", Path(__file__).resolve().parent)
    e.copy_files()
    e.edit(README, OLD, NEW, label="init_params + deep_check")
    e.bump_version(OLD_VERSION, NEW_VERSION)
    e.changelog(NEW_VERSION, CHANGELOG_ENTRY)
    e.finish()
