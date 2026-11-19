"""Oprava tří testů v simplibs-validate (spouštějte z kořene knihovny validate, kde je pyproject.toml).

    python fix_validate_tests.py [--dry-run]

Přepíše dva testovací soubory ve složce tests/testing/:
  * test_assert_type_contract_description.py   (popis rozloženého typu je 'int & positive integer')
  * test_assert_validate_wrapper_drift.py      (špatný typ výjimky se testuje přes nativní TypeError;
                                                přibyl test, že podtřída očekávané výjimky projde)
Konce řádků zachová, druhé spuštění nic nezmění.
"""

import sys
from pathlib import Path

FILES = {
    'test_assert_type_contract_description.py': r'''"""Tests for assert_type_contract — pinning the description of the decomposed rule."""
from typing import Annotated, Any

import pytest
from _pytest.outcomes import Failed

from simplibs.exception import ValidationError
from simplibs.rules import Rule
from simplibs.validate.testing import assert_type_contract


class PositiveIntRule(Rule):
    """Rule checking positive integer values, with a pinned description."""

    def is_valid(self, value: Any) -> bool:
        return isinstance(value, int) and value > 0

    def build_exception(
        self, value: Any, value_name: str = "value", context: str = ""
    ) -> ValidationError:
        return ValidationError(
            problem="Value must be positive integer.",
            expected="Integer > 0.",
            how_to_fix="Provide positive integer.",
            label=value_name,
            value=value,
            context=context,
            error_name="NOT_POSITIVE_INT",
            exception=ValueError,
        )

    def describe(self) -> str:
        return "positive integer"


PositiveInt = Annotated[int, PositiveIntRule()]


def test_expected_description_matching_passes(subtests):
    assert_type_contract(
        subtests,
        type_=PositiveInt,
        valid_values=[1, 42],
        invalid_values=[0, -1],
        # `Annotated[int, rule]` is decomposed into the type check and the rule, joined by AllOf
        expected_description="int & positive integer",
        verbose=False,
    )


def test_expected_description_mismatch_fails(subtests):
    with pytest.raises((AssertionError, Failed), match="describe"):
        assert_type_contract(
            subtests,
            type_=PositiveInt,
            valid_values=[1],
            invalid_values=[0],
            expected_description="natural number",
            verbose=False,
        )


def test_description_is_not_checked_when_not_given(subtests):
    """Verify that omitting expected_description keeps the old behavior (generic contract only)."""
    assert_type_contract(
        subtests,
        type_=PositiveInt,
        valid_values=[1],
        invalid_values=[0],
        verbose=False,
    )
''',
    'test_assert_validate_wrapper_drift.py': r'''"""Tests for assert_validate_wrapper — drift in both directions, exception type and subtest names."""
from contextlib import contextmanager
from typing import Any

import pytest

from simplibs.exception import ParamError, ValidationError
from simplibs.validate.testing import assert_validate_wrapper


def _factory(*, min_value: int | None = None):
    """Stands in for a *_rule factory with one rule parameter."""


def _wrapper(value: Any, *, min_value=None, value_name=None, context=None, return_bool=False, return_value=False):
    """A wrapper that follows its factory; invalid values (not int) raise ParamError."""
    if isinstance(value, int):
        return value if return_value else True
    if return_bool:
        return False
    raise ParamError("not an int")


class RecordingSubtests:
    """Records the names of the subtests; a failing check is recorded and the test goes on."""

    def __init__(self) -> None:
        self.names: list[str] = []

    @contextmanager
    def test(self, name: str):
        self.names.append(name)
        yield


def _assert_wrapper(wrapper, **overrides):
    kwargs = dict(
        validate_func=wrapper,
        rule_factory=_factory,
        valid_value=1,
        invalid_value="x",
        expected_exception_type=ParamError,
        verbose=False,
    )
    kwargs.update(overrides)
    assert_validate_wrapper(RecordingSubtests(), **kwargs)


def test_compliant_wrapper_passes():
    _assert_wrapper(_wrapper)


def test_extra_parameter_on_the_wrapper_is_drift():
    """Verify that a parameter added to the wrapper and forgotten on the factory is reported."""

    def drifted(value: Any, *, min_value=None, extra=None, value_name=None, context=None,
                return_bool=False, return_value=False):
        return _wrapper(value, min_value=min_value, return_bool=return_bool, return_value=return_value)

    with pytest.raises(AssertionError, match=r"\['extra'\]"):
        _assert_wrapper(drifted)


def test_var_args_and_kwargs_on_the_wrapper_are_not_drift():
    """Verify that *args / **kwargs are not counted as extra parameters."""

    def flexible(value: Any, *args, min_value=None, value_name=None, context=None,
                 return_bool=False, return_value=False, **kwargs):
        return _wrapper(value, return_bool=return_bool, return_value=return_value)

    _assert_wrapper(flexible)


def test_a_differently_named_value_parameter_is_not_drift():
    """Verify that the first parameter (the validated value) is allowed whatever it is called."""

    def renamed(candidate: Any, *, min_value=None, value_name=None, context=None,
                return_bool=False, return_value=False):
        return _wrapper(candidate, return_bool=return_bool, return_value=return_value)

    _assert_wrapper(renamed)


def test_wrong_exception_type_is_reported_with_both_names():
    """Verify that a wrapper failing with a native exception instead of the expected one is caught."""

    def raises_native(value: Any, *, min_value=None, value_name=None, context=None,
                      return_bool=False, return_value=False):
        if isinstance(value, int):
            return value if return_value else True
        if return_bool:
            return False
        raise TypeError("native error")

    with pytest.raises(AssertionError, match=r"to raise ValidationError, got TypeError"):
        _assert_wrapper(raises_native, expected_exception_type=ValidationError)


def test_a_subclass_of_the_expected_exception_is_accepted():
    """Verify the isinstance check: ParamError is a ValidationError, so the default expectation accepts it."""
    _assert_wrapper(_wrapper, expected_exception_type=ValidationError)


def test_intro_is_placed_before_the_wrapper_name():
    """Verify the subtest names: `{intro}[wrapper name] check`."""
    subtests = RecordingSubtests()

    assert_validate_wrapper(
        subtests,
        validate_func=_wrapper,
        rule_factory=_factory,
        valid_value=1,
        invalid_value="x",
        expected_exception_type=ParamError,
        intro="case 1: ",
    )

    assert subtests.names[0] == "case 1: [_wrapper] signature_rule_params"
    assert "case 1: [_wrapper] signature_no_extra_params" in subtests.names
''',
}

TARGET_DIR = Path("tests/testing")


def main() -> int:
    dry = "--dry-run" in sys.argv[1:]
    if not Path("pyproject.toml").exists() or not TARGET_DIR.is_dir():
        print("Spusťte skript z kořene knihovny validate (musí být vidět pyproject.toml a složka tests/testing).")
        return 2
    if 'name = "simplibs-validate"' not in Path("pyproject.toml").read_text(encoding="utf-8"):
        print("pyproject.toml nepatří knihovně simplibs-validate, nic nezapisuji.")
        return 2

    changed = 0
    for name, text in FILES.items():
        path = TARGET_DIR / name
        eol = "\n"
        if path.exists():
            raw = path.read_bytes()
            eol = "\r\n" if b"\r\n" in raw else "\n"
            if raw.decode("utf-8").replace("\r\n", "\n") == text:
                print(f"  = beze změny   {path.as_posix()}")
                continue
            verb = "přepsán"
        else:
            verb = "nový"
        print(f"  + {verb:<12} {path.as_posix()}")
        if not dry:
            path.write_bytes(text.replace("\n", eol).encode("utf-8"))
        changed += 1
    print(f"-- hotovo: změněno {changed}{' (DRY-RUN, nic nezapsáno)' if dry else ''}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
