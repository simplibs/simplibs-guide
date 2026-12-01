import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.check_library._helpers.ignore_rules._validations import validate_ignore_rules


GOOD = {"path": "docs/**", "reason": "the guides name the tokens"}
KNOWN = ("todo-left", "link-broken")


@pytest.mark.parametrize(
    "value",
    [
        pytest.param([], id="no-rules"),
        pytest.param([GOOD], id="one-rule"),
        pytest.param([GOOD, {"path": "tests/**", "reason": "data"}], id="two-rules"),
        pytest.param([{"path": "a..b/**", "reason": "two dots in a name are no up-step"}], id="dots-inside-a-name"),
        pytest.param([{**GOOD, "checks": ["link-broken"]}], id="a-rule-with-one-check"),
        pytest.param([{**GOOD, "checks": ["todo-left", "link-broken"]}], id="a-rule-with-two-checks"),
    ],
)
def test_rules_that_are_written_as_expected_pass(value: object) -> None:
    assert validate_ignore_rules(value, KNOWN) is None


CHECKS_PROBLEM = "`checks` is a list of at least one name, each one of: todo-left, link-broken"


@pytest.mark.parametrize(
    ("value", "problem"),
    [
        pytest.param("docs/**", "`ignore` must be an array of tables", id="a-text-instead-of-an-array"),
        pytest.param({"path": "a", "reason": "r"}, "`ignore` must be an array of tables", id="a-table-instead-of-an-array"),
        pytest.param(["docs/**"], "a rule must be a table with a `path` and a `reason`", id="a-text-instead-of-a-table"),
        pytest.param([{**GOOD, "checks": "link-broken"}], CHECKS_PROBLEM, id="checks-is-a-text"),
        pytest.param([{**GOOD, "checks": []}], CHECKS_PROBLEM, id="checks-is-empty"),
        pytest.param([{**GOOD, "checks": ["missing-file"]}], CHECKS_PROBLEM, id="a-check-that-may-not-be-named"),
        pytest.param([{**GOOD, "checks": ["link-broken", 3]}], CHECKS_PROBLEM, id="a-name-that-is-no-text"),
        pytest.param([{"path": "a", "reason": "r", "why": "x"}], "a rule has only a `path`, a `reason` and, if needed, `checks`", id="another-key"),
        pytest.param([{"reasn": "r", "path": "a"}], "a rule has only a `path`, a `reason` and, if needed, `checks`", id="a-typo-in-a-key"),
        pytest.param([{"reason": "r"}], "a rule needs a `path` that is a text and is not empty", id="no-path"),
        pytest.param([{"path": 1, "reason": "r"}], "a rule needs a `path` that is a text and is not empty", id="a-path-that-is-no-text"),
        pytest.param([{"path": "  ", "reason": "r"}], "a rule needs a `path` that is a text and is not empty", id="an-empty-path"),
        pytest.param([{"path": "a"}], "a rule needs a `reason` that is a text and is not empty", id="no-reason"),
        pytest.param([{"path": "a", "reason": ""}], "a rule needs a `reason` that is a text and is not empty", id="an-empty-reason"),
        pytest.param([{"path": "/docs/**", "reason": "r"}], "a `path` is relative to the library folder, is written with `/` and has no `..`", id="an-absolute-path"),
        pytest.param([{"path": "docs\\a.md", "reason": "r"}], "a `path` is relative to the library folder, is written with `/` and has no `..`", id="a-backslash"),
        pytest.param([{"path": "../a", "reason": "r"}], "a `path` is relative to the library folder, is written with `/` and has no `..`", id="an-up-step-first"),
        pytest.param([{"path": "a/../b", "reason": "r"}], "a `path` is relative to the library folder, is written with `/` and has no `..`", id="an-up-step-inside"),
    ],
)
def test_rules_that_are_written_wrong_are_refused_with_what_is_wrong(value: object, problem: str) -> None:
    with pytest.raises(GuideError) as caught:
        validate_ignore_rules(value, KNOWN)

    assert caught.value.error_name == "GUIDE_CHECK_IGNORE_INVALID_ERROR"
    assert caught.value.what == f"The rules of `[tool.simplibs-guide.check]` in `pyproject.toml` are not valid: {problem}."


def test_the_rule_that_is_wrong_is_the_value_of_the_error() -> None:
    bad = {"path": "a"}

    with pytest.raises(GuideError) as caught:
        validate_ignore_rules([GOOD, bad], KNOWN)

    assert caught.value.value == bad


def test_the_first_wrong_rule_is_the_one_that_is_reported() -> None:
    with pytest.raises(GuideError) as caught:
        validate_ignore_rules([{"path": "a"}, {"reason": "r"}], KNOWN)

    assert "needs a `reason`" in caught.value.what
