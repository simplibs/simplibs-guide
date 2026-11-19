"""Balíček pro simplibs-serialize: audit testing nástrojů (dávka 3).

    python apply.py <cesta k repozitáři simplibs-serialize> [--dry-run]

Co udělá
    1. Přepíše assert_round_trip.py a přidá 1 nový testovací soubor (názvy, intro, verbose=False).
    2. Upraví DEVĚT existujících testů v tests/testing/test_assert_round_trip.py, které pinovaly staré
       názvy subtestů (rozhodnutí R2, možnost A: názvy mají nově prefix [anotace]).
    3. Upraví testing README, přidá položku do CHANGELOG.md a zvýší verzi v pyproject.toml.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _engine import Engine  # noqa: E402

# --- nastavení vydání ---------------------------------------------------------------------------
OLD_VERSION = "0.1.0"
NEW_VERSION = "0.1.1"
RELEASE_DATE = "2026-11-18"
# -------------------------------------------------------------------------------------------------

CHANGELOG_ENTRY = f"""
## [{NEW_VERSION}] - {RELEASE_DATE}

### 🔄 Changed

* **`assert_round_trip` subtest names carry the annotation.** Every name now starts with
  `[annotation]` (`[Config]`, `[list[Point]]`), or with `intro` when it is given. Two calls in one
  test used to produce identical names, and a failing report could not say which value failed.
  **Behavior change** of the testing helper: a test that compares the exact old subtest names has to
  add the prefix.
* **`assert_round_trip` goes through `maybe_subtest`**, like `assert_action` and `assert_pattern`:
  with `verbose=False` no subtest is created (`subtests` may then be `None`) and the first failed
  check raises at once.

### ✨ Added

* **`assert_round_trip(verbose=..., intro=...)`**: `verbose` (default `True`) and `intro` (replaces the
  default `[annotation]` prefix of the subtest names).

### 📋 Improved

* **Tests**: nine tests of `assert_round_trip` adjusted to the prefixed names; new tests for the
  names, `intro` and `verbose=False`.
"""

TEST = "tests/testing/test_assert_round_trip.py"
README = "docs/README_SERIALIZE_TESTING.md"

if __name__ == "__main__":
    e = Engine("simplibs-serialize", Path(__file__).resolve().parent)
    e.copy_files()

    # ---- the nine tests: names now carry the prefix [annotation] ----
    old = '_JSON_TEXT = "from_json(to_json(value)) equals the value"\n'
    e.edit(TEST, old, old + (
        '\n\ndef _names(label: str) -> tuple[str, str, str, str]:\n'
        '    """The four subtest names of a call whose annotation is called `label` (`[label] check`)."""\n'
        '    return tuple(f"[{label}] {text}" for text in (_VALID_JSON, _SAME_DATA, _STRUCTURE, _JSON_TEXT))\n'
    ), label="helper _names")

    e.edit(TEST,
           "    assert subtests.names == [_VALID_JSON, _SAME_DATA, _STRUCTURE, _JSON_TEXT]\n",
           '    assert subtests.names == list(_names("Point"))\n',
           label="test: all four checks")
    e.edit(TEST,
           "    assert _SAME_DATA in subtests.names\n    assert subtests.failed == []\n",
           '    assert _names("set")[1] in subtests.names\n    assert subtests.failed == []\n',
           label="test: set of text")
    e.edit(TEST,
           "    # `type(value)` is just `list`, so the points come back as plain dicts\n"
           "    assert subtests.failed == [_STRUCTURE, _JSON_TEXT]\n",
           "    # `type(value)` is just `list`, so the points come back as plain dicts\n"
           '    assert subtests.failed == list(_names("list")[2:])\n',
           label="test: list of dataclasses")
    e.edit(TEST,
           "    assert subtests.names == [_VALID_JSON, _SAME_DATA, _STRUCTURE]\n",
           '    assert subtests.names == list(_names("Point")[:3])\n',
           label="test: check_json off")
    e.edit(TEST,
           "    assert plain.failed == [_STRUCTURE, _JSON_TEXT]\n",
           '    assert plain.failed == list(_names("Measure")[2:])\n',
           label="test: nan")
    e.edit(TEST,
           "    assert subtests.failed == [_STRUCTURE, _JSON_TEXT]\n    error = subtests.error_of(_STRUCTURE)\n",
           '    assert subtests.failed == list(_names("Money")[2:])\n    error = subtests.error_of(_names("Money")[2])\n',
           label="test: handlers do not invert")
    e.edit(TEST,
           '    assert _SAME_DATA in subtests.failed\n    assert "two calls gave different data" in str(subtests.error_of(_SAME_DATA))\n',
           '    assert _names("Counted")[1] in subtests.failed\n'
           '    assert "two calls gave different data" in str(subtests.error_of(_names("Counted")[1]))\n',
           label="test: different data each time")
    e.edit(TEST,
           "    assert _VALID_JSON in subtests.failed\n",
           '    assert _names("Counted")[0] in subtests.failed\n',
           label="test: json rejects")
    e.edit(TEST,
           "    assert subtests.names == [_VALID_JSON]\n    assert subtests.failed == [_VALID_JSON]\n",
           '    assert subtests.names == [_names("object")[0]]\n    assert subtests.failed == [_names("object")[0]]\n',
           label="test: serialize fails")

    # ---- README ----
    e.edit(README,
           "The function does not raise — a failed check is a failed\nsubtest.\n",
           "With `verbose=True` (the default) the function does not raise — a failed check is a failed\n"
           "subtest. With `verbose=False` no subtest is created (`subtests` may then be `None`) and the\n"
           "first failed check raises.\n",
           label="README: verbose")
    old = "## A note on what each check catches\n"
    e.edit(README, old, (
        "## A note on the subtest names\n\n"
        "Every name starts with `[annotation]` (`[Config]`, `[list[Point]]`), or with `intro` when it is\n"
        "given. Without it, two calls in one test produced identical names and the report could not say\n"
        "which value failed.\n\n"
    ) + old, label="README: names")
    e.edit(README,
           "* `subtests` (*Any*): The `subtests` fixture of pytest 9+.\n",
           "* `subtests` (*Any*): The `subtests` fixture of pytest 9+. May be `None` when `verbose=False`.\n",
           label="README: subtests param")
    old = "If `False`, only the structure round trip is checked (checks 1 to 3).\n"
    e.edit(README, old, old + (
        "* `verbose` (*bool*, keyword-only, default `True`): If `True`, each check is an isolated subtest; if `False`,\n"
        "  no subtest is created and the first failed check raises.\n"
        "* `intro` (*str*, keyword-only, default `\"\"`): Prefix of the subtest names, replacing the default `[annotation]`.\n"
    ), label="README: params")
    old = "with the message of the assertion or the card that failed.\n"
    e.edit(README, old, old.rstrip("\n") + " With `verbose=False` the first failed check raises instead.\n",
           label="README: raises")

    e.edit(README,
           "target = type(value) if annotation is None else annotation\n"
           "same = compare if compare is not None else (lambda left, right: left == right)\n",
           "target = type(value) if annotation is None else annotation\n"
           "same = compare if compare is not None else (lambda left, right: left == right)\n"
           "prefix = f\"{intro} \" if intro else f\"[{_name_of(target)}] \"     # names the checks\n",
           label="README: under the hood prefix")
    for text, tail in (
        ("serialize returns valid JSON-compatible data", ""),
        ("serialize returns the same data every time", ""),
        ("deserialize(serialize(value)) equals the value", ""),
        ("from_json(to_json(value)) equals the value", ""),
    ):
        e.edit(README,
               f'subtests.test(msg="{text}"):',
               f'maybe_subtest(subtests, name=f"{{prefix}}{text}", verbose=verbose):',
               label=f"README: hood '{text[:22]}'")

    e.bump_version(OLD_VERSION, NEW_VERSION)
    e.changelog(NEW_VERSION, CHANGELOG_ENTRY)
    e.finish()
