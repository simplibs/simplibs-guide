from collections.abc import Callable

from simplibs.guide.logic.check_library._helpers.ignore_rules._validations._raise_check_ignore_invalid_error import _raise_check_ignore_invalid_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    rule = {"path": "docs/**"}

    assert_card(
        lambda: _raise_check_ignore_invalid_error("a rule needs a `reason` that is a text and is not empty", rule),
        error_name="GUIDE_CHECK_IGNORE_INVALID_ERROR",
        what="The rules of `[tool.simplibs-guide.check]` in `pyproject.toml` are not valid: a rule needs a `reason` that is a text and is not empty.",
        value=rule,
        expected="an array of tables, each with a `path` (a pattern such as `docs/**`) and a `reason`",
        how_to_fix=(
            "Write each rule as `[[tool.simplibs-guide.check.ignore]]` with a `path` and a `reason`.",
            "A `path` is relative to the library folder and is written with `/`; `*` stands for a part of a name and `**` for any folders.",
        ),
    )


def test_the_value_may_be_anything_that_was_in_the_file(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_check_ignore_invalid_error("`ignore` must be an array of tables", "docs/**"),
        error_name="GUIDE_CHECK_IGNORE_INVALID_ERROR",
        what="The rules of `[tool.simplibs-guide.check]` in `pyproject.toml` are not valid: `ignore` must be an array of tables.",
        value="docs/**",
        expected="an array of tables, each with a `path` (a pattern such as `docs/**`) and a `reason`",
        how_to_fix=(
            "Write each rule as `[[tool.simplibs-guide.check.ignore]]` with a `path` and a `reason`.",
            "A `path` is relative to the library folder and is written with `/`; `*` stands for a part of a name and `**` for any folders.",
        ),
    )
