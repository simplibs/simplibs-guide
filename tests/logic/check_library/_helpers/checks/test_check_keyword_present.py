import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_keyword_present import check_keyword_present


@pytest.mark.parametrize(
    "texts",
    [
        pytest.param({"pyproject.toml": '[project]\nkeywords = ["simplibs-demo"]\n'}, id="present"),
        pytest.param({}, id="no-pyproject"),
        pytest.param({"pyproject.toml": "[[["}, id="unreadable"),
    ],
)
def test_nothing_is_found(texts: dict[str, str]) -> None:
    assert check_keyword_present(texts, "simplibs-demo") == []


@pytest.mark.parametrize("keywords", ['["simplibs"]', '"simplibs-demo"'])
def test_a_missing_keyword_is_a_finding(keywords: str) -> None:
    findings = check_keyword_present({"pyproject.toml": f"[project]\nkeywords = {keywords}\n"}, "simplibs-demo")

    assert [finding["id"] for finding in findings] == ["keyword-missing:pyproject.toml"]
