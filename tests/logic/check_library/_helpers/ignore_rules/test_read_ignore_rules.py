import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.check_library._helpers.ignore_rules import read_ignore_rules


RULES = """
[project]
name = "simplibs-demo"

[[tool.simplibs-guide.check.ignore]]
path = "docs/**"
reason = "the guides name the tokens on purpose"

[[tool.simplibs-guide.check.ignore]]
path = "tests/**"
reason = "the tests write tokens as data"
"""


def test_the_rules_come_in_the_order_they_are_written() -> None:
    assert read_ignore_rules({"pyproject.toml": RULES}) == [
        {"path": "docs/**", "reason": "the guides name the tokens on purpose"},
        {"path": "tests/**", "reason": "the tests write tokens as data"},
    ]


@pytest.mark.parametrize(
    "texts",
    [
        pytest.param({}, id="no-pyproject"),
        pytest.param({"pyproject.toml": ""}, id="an-empty-pyproject"),
        pytest.param({"pyproject.toml": "this is [not toml"}, id="a-pyproject-that-is-not-toml"),
        pytest.param({"pyproject.toml": "[project]\nname = 'x'\n"}, id="no-tool-table"),
        pytest.param({"pyproject.toml": "tool = 'x'\n"}, id="tool-is-not-a-table"),
        pytest.param({"pyproject.toml": "[tool.pytest]\nx = 1\n"}, id="another-tool"),
        pytest.param({"pyproject.toml": "[tool.simplibs-guide]\nx = 1\n"}, id="no-check-table"),
        pytest.param({"pyproject.toml": "[tool.simplibs-guide.check]\nx = 1\n"}, id="no-ignore-key"),
        pytest.param({"other.toml": RULES}, id="the-rules-are-read-only-from-pyproject"),
    ],
)
def test_where_there_are_no_rules_there_is_an_empty_list(texts: dict[str, str]) -> None:
    assert read_ignore_rules(texts) == []


def test_an_empty_array_is_no_rules() -> None:
    assert read_ignore_rules({"pyproject.toml": "[tool.simplibs-guide.check]\nignore = []\n"}) == []


def test_rules_that_are_written_wrong_are_refused() -> None:
    with pytest.raises(GuideError) as caught:
        read_ignore_rules({"pyproject.toml": "[tool.simplibs-guide.check]\nignore = 'docs/**'\n"})

    assert caught.value.error_name == "GUIDE_CHECK_IGNORE_INVALID_ERROR"


def test_a_rule_without_a_reason_is_refused() -> None:
    text = "[[tool.simplibs-guide.check.ignore]]\npath = 'docs/**'\n"

    with pytest.raises(GuideError) as caught:
        read_ignore_rules({"pyproject.toml": text})

    assert caught.value.error_name == "GUIDE_CHECK_IGNORE_INVALID_ERROR"
    assert "needs a `reason`" in caught.value.what


def test_a_rule_keeps_the_checks_it_names() -> None:
    text = "[[tool.simplibs-guide.check.ignore]]\npath = 'docs/**'\nreason = 'r'\nchecks = ['link-broken', 'todo-left']\n"

    assert read_ignore_rules({"pyproject.toml": text}) == [{"path": "docs/**", "reason": "r", "checks": ["link-broken", "todo-left"]}]


def test_a_rule_without_checks_has_no_key_checks() -> None:
    rules = read_ignore_rules({"pyproject.toml": RULES})

    assert all("checks" not in rule for rule in rules)


def test_a_name_of_a_check_that_does_not_exist_is_refused() -> None:
    text = "[[tool.simplibs-guide.check.ignore]]\npath = 'docs/**'\nreason = 'r'\nchecks = ['link-brokn']\n"

    with pytest.raises(GuideError) as caught:
        read_ignore_rules({"pyproject.toml": text})

    assert caught.value.error_name == "GUIDE_CHECK_IGNORE_INVALID_ERROR"
    assert "`checks` is a list of at least one name" in caught.value.what


def test_a_check_of_the_skeleton_cannot_be_named() -> None:
    text = "[[tool.simplibs-guide.check.ignore]]\npath = 'docs/**'\nreason = 'r'\nchecks = ['missing-file']\n"

    with pytest.raises(GuideError) as caught:
        read_ignore_rules({"pyproject.toml": text})

    assert caught.value.error_name == "GUIDE_CHECK_IGNORE_INVALID_ERROR"


def test_the_texts_are_not_changed() -> None:
    texts = {"pyproject.toml": RULES, "a.md": "text"}

    read_ignore_rules(texts)

    assert texts == {"pyproject.toml": RULES, "a.md": "text"}
