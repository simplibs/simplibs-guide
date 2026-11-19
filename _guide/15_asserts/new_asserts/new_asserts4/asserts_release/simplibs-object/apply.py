"""Balíček pro simplibs-object: audit testing nástrojů (dávka 3).

    python apply.py <cesta k repozitáři simplibs-object> [--dry-run]

Co udělá
    1. Přepíše 9 souborů v src/simplibs/object/testing/ a přidá 1 nový testovací soubor.
    2. Upraví testing README (kaskáda verbose_value_change, kontrola hodnoty u immutable, délka u downward).
    3. Přidá položku do CHANGELOG.md a zvýší verzi v pyproject.toml.

Po aplikaci spusťte `pytest` v tomto repozitáři a potom i v simplibs-logger: jeho testy v
tests/definitions/ volají assert_simple_object s test_immutability, které je teď přísnější
(hodnota musí být platná a odlišná od aktuální).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _engine import Engine  # noqa: E402

# --- nastavení vydání ---------------------------------------------------------------------------
OLD_VERSION = "0.1.1"
NEW_VERSION = "0.1.2"
RELEASE_DATE = "2026-11-18"
# -------------------------------------------------------------------------------------------------

CHANGELOG_ENTRY = f"""
## [{NEW_VERSION}] - {RELEASE_DATE}

### 🐛 Fixed

* **`assert_immutable_behavior` could pass while proving nothing.** Any exception counted as
  "assignment rejected", so a `new_value` that the class would reject anyway (invalid) or that equals
  the current value made the check green. A new subtest `new_value_is_acceptable` first requires the
  value to be valid for the class and different from the current one, as `assert_value_change` does for
  the mutable case. **Behavior change** of the testing helper: a test passing such a value now fails.
* **`assert_reactivity_downward` compared with `zip`**, which stops at the shorter side: a
  `decompose_value` returning too few (or too many) values left the remaining inner components unchecked
  and the test green. The two lengths are compared first.
* **`verbose_value_change` cascade in `assert_simple_object`** used `or`, which turned detailed reporting
  back on after an earlier stage had already reported the value change. It now uses `and`, as the
  documentation always described: detailed only while no earlier stage reported it.
* **`assert_value_change`**: `InnerValue.as_instance_tuple` returns the bare `UNSET` (not a pair) when
  the path cannot be resolved; unpacking it failed with a confusing `TypeError`. The result is checked
  first, so a wrong path is reported as "could not be resolved".
* **`assert_user_instance_creation`** could end on an unbound name when the creation failed in verbose
  mode. It now returns `None` in that case, and `assert_simple_object` stops there instead of going on
  with `None`.
* **`assert_class_inheritance`**: passing something that is not a class raised `TypeError` from
  `issubclass`; it is now a failed check with a message.

### 🔄 Changed

* **Failure messages**: the plain `assert` statements of the testing package now say what was expected
  (pytest does not rewrite the asserts of an installed package, so they failed with an empty text).

### 📋 Improved

* **Tests**: new tests for the acceptable-value check and the non-class guard.
* **Documentation**: corrected design notes (`TestMixin` is not used by the method-level assertions;
  "directly or indirectly" for the inheritance contract).
"""

README = "docs/testing/README_OBJECT_TESTING.md"

if __name__ == "__main__":
    e = Engine("simplibs-object", Path(__file__).resolve().parent)
    e.copy_files()

    e.edit(README,
           "verbose_value_change = verbose_value_change or test_reactivity_up is UNSET\n",
           "verbose_value_change = verbose_value_change and test_reactivity_up is UNSET\n",
           label="cascade: upward")
    e.edit(README,
           "verbose_value_change = verbose_value_change or test_reactivity_down is UNSET\n",
           "verbose_value_change = verbose_value_change and test_reactivity_down is UNSET\n",
           label="cascade: downward")

    e.edit(README,
           "2. original_id, original_value = id(instance), instance.value\n"
           "3. instance.value = new_value  MUST raise an exception\n"
           "4. id(instance) MUST remain the same\n"
           "5. instance.value MUST remain the same as original_value\n",
           "2. original_id, original_value = id(instance), instance.value\n"
           "3. new_value MUST be valid for the class and differ from original_value\n"
           "   (otherwise fail: a rejected assignment of such a value proves nothing)\n"
           "4. instance.value = new_value  MUST raise an exception\n"
           "5. id(instance) MUST remain the same\n"
           "6. instance.value MUST remain the same as original_value\n",
           label="immutable steps")

    e.edit(README,
           "5. For every inner: getattr(instance, inner.meta.name_snake) must match\n"
           "   the corresponding value from expected_values (zipped in order)\n",
           "5. len(expected_values) MUST equal the number of inners (otherwise fail:\n"
           "   `zip` would stop at the shorter side and leave inners unchecked)\n"
           "\n"
           "6. For every inner: getattr(instance, inner.meta.name_snake) must match\n"
           "   the corresponding value from expected_values (zipped in order)\n",
           label="downward length")

    e.bump_version(OLD_VERSION, NEW_VERSION)
    e.changelog(NEW_VERSION, CHANGELOG_ENTRY)
    e.finish()
