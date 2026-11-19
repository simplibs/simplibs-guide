"""Balíček pro simplibs-actions: audit testing nástrojů (dávka 3).

    python apply.py <cesta k repozitáři simplibs-actions> [--dry-run]

Co udělá
    1. Přepíše 5 souborů v src/simplibs/actions/testing/ a přidá 1 nový testovací soubor.
    2. Přepíše DVA existující testy v tests/testing/test_assert_action.py: hlídaly staré tiché přeskočení
       (rozhodnutí R1, možnost A: nově ValueError).
    3. Upraví 2 testing README, přidá položku do CHANGELOG.md a zvýší verzi v pyproject.toml.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _engine import Engine  # noqa: E402

# --- nastavení vydání ---------------------------------------------------------------------------
OLD_VERSION = "0.2.2"
NEW_VERSION = "0.2.3"
RELEASE_DATE = "2026-11-18"
# -------------------------------------------------------------------------------------------------

CHANGELOG_ENTRY = f"""
## [{NEW_VERSION}] - {RELEASE_DATE}

### 🔄 Changed

* **`assert_action` raises `ValueError` for checks that would silently never run.** A test that asks
  for a check which cannot run is a mistake of the test, and used to stay green for the wrong reason.
  The call now fails before any check with a message naming the option:
  `invalid_init_params` without `action_class`; `expected_input_type`, `expected_output_type` or
  `invalid_init_params` together with `deep_check=False`; `expected_outputs` without `valid_values`.
  **Behavior change** of the testing helper: the old tests that documented the silent skip were
  rewritten to expect the `ValueError`.
* **`assert_action_alias` raises `ValueError` when only one of `sample_action` and `expected_output`
  is given** (the smoke test needs both and would silently not run). An alias is checked on identity
  alone by giving neither.
* **`assert_action_alias` subtest names** now carry the alias name, `{{intro}}[alias] test_alias_is_canonical`
  and `{{intro}}[alias] test_smoke_run`, so two calls in one test can be told apart.
* **Failure messages**: the plain `assert` statements of the testing package now say what was expected
  (pytest does not rewrite the asserts of an installed package, so they failed with an empty text).

### ✨ Added

* **Async smoke run in `assert_action_alias`**: a native-async `sample_action` is run through `acall`
  (its `__call__` is only a misuse guard).

### 📋 Improved

* **Tests**: new tests for the guards and for the alias subtest names and async smoke run; two tests
  rewritten from "silently skipped" to "raises `ValueError`".
"""

TEST_FILE = "tests/testing/test_assert_action.py"

OLD_TEST_1 = '''def test_assert_action_skips_construction_check_without_action_class(subtests):
    """Verify that invalid_init_params alone, without action_class, is silently skipped (not an error)."""
    action = _double()

    assert_action(
        subtests,
        action,
        invalid_init_params=[((), {"bogus": 1})],
        verbose=False,
    )
'''
NEW_TEST_1 = '''def test_assert_action_rejects_init_params_without_action_class(subtests):
    """Verify that invalid_init_params without action_class is a mistake of the test: ValueError, not a silent skip."""
    action = _double()

    with pytest.raises(ValueError, match="action_class"):
        assert_action(
            subtests,
            action,
            invalid_init_params=[((), {"bogus": 1})],
            verbose=False,
        )
'''

OLD_TEST_2 = '''def test_assert_action_construction_check_is_gated_by_deep_check(subtests):
    """Verify that with deep_check=False the construction sweep is not run at all.

    The 'invalid' init params below are in fact valid, so the sweep would fail if it ran.
    """

    @to_action
    def _greet(data: dict, prefix: str) -> str:
        return f"{prefix}, {data['name']}!"

    assert_action(
        subtests,
        _greet(prefix="Hi"),
        action_class=_greet,
        invalid_init_params=[((), {"prefix": "perfectly-valid"})],
        deep_check=False,
        verbose=False,
    )
'''
NEW_TEST_2 = '''def test_assert_action_rejects_init_params_with_deep_check_false(subtests):
    """Verify that the construction sweep is never silently skipped by deep_check=False: ValueError.

    The 'invalid' init params below are in fact valid, so a sweep that ran would fail; the call must
    be rejected before that, because the sweep would otherwise never run and the test look green.
    """

    @to_action
    def _greet(data: dict, prefix: str) -> str:
        return f"{prefix}, {data['name']}!"

    with pytest.raises(ValueError, match="deep_check=False"):
        assert_action(
            subtests,
            _greet(prefix="Hi"),
            action_class=_greet,
            invalid_init_params=[((), {"prefix": "perfectly-valid"})],
            deep_check=False,
            verbose=False,
        )
'''

ACTION_README = "docs/README_TESTING_ASSERT_ACTION.md"
ALIAS_README = "docs/README_TESTING_ASSERT_ACTION_ALIAS.md"

if __name__ == "__main__":
    e = Engine("simplibs-actions", Path(__file__).resolve().parent)
    e.copy_files()

    e.edit(TEST_FILE, OLD_TEST_1, NEW_TEST_1, label="test 1: without action_class")
    e.edit(TEST_FILE, OLD_TEST_2, NEW_TEST_2, label="test 2: deep_check=False")

    # --- assert_action README ---
    old = "  `deep_check` is `True`.\n* **`action_class`**"
    e.edit(ACTION_README, old, (
        "  `deep_check` is `True`; giving them with `deep_check=False` raises `ValueError`.\n* **`action_class`**"
    ), label="types + deep_check=False")

    old = "  `(args, kwargs)` pairs expected to raise on construction. Requires `action_class`,\n  runs only when `deep_check` is `True`.\n"
    e.edit(ACTION_README, old, old + (
        "  Without `action_class`, or with `deep_check=False`, the call raises `ValueError`.\n"
    ), label="init params guard")

    old = "confusing off-by-one `IndexError` mid-sweep.\n"
    e.edit(ACTION_README, old, old + (
        "\nThe same goes for options that could never run: `expected_outputs` without `valid_values`,\n"
        "`invalid_init_params` without `action_class`, and `expected_input_type`, `expected_output_type`\n"
        "or `invalid_init_params` together with `deep_check=False`. They raise `ValueError` before any\n"
        "check, instead of leaving a test green for the wrong reason.\n"
    ), label="ValueError paragraph")

    # --- assert_action_alias README ---
    old = "  `sample_action` are both given.\n"
    e.edit(ALIAS_README, old, old + (
        "  Giving only one of the two raises `ValueError` (the smoke test would silently not run).\n"
    ), label="pair guard")

    old = "* **`intro`** (`str`, default `\"\"`): Prefix for generated subtest names.\n"
    e.edit(ALIAS_README, old, (
        "* **`intro`** (`str`, default `\"\"`): Prefix for generated subtest names. They read\n"
        "  `{intro}[alias name] test_alias_is_canonical` and `{intro}[alias name] test_smoke_run`.\n"
    ), label="alias names")

    old = ("# 2. Optional end-to-end smoke test\n"
           "if sample_action is not None and expected_output is not UNSET:\n"
           "    result = sample_action(sample_input)\n"
           "    assert result == expected_output\n")
    e.edit(ALIAS_README, old, (
        "# 2. Optional end-to-end smoke test (a native-async action goes through acall)\n"
        "if sample_action is not None:\n"
        "    if getattr(sample_action, \"is_async\", False):\n"
        "        result = asyncio.run(sample_action.acall(sample_input))\n"
        "    else:\n"
        "        result = sample_action(sample_input)\n"
        "    assert result == expected_output\n"
    ), label="smoke block")

    e.bump_version(OLD_VERSION, NEW_VERSION)
    e.changelog(NEW_VERSION, CHANGELOG_ENTRY)
    e.finish()
