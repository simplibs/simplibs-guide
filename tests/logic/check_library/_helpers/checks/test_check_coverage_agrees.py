import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_coverage_agrees import check_coverage_agrees


GOOD = '[tool.coverage.run]\nsource = ["simplibs.demo"]\n[tool.coverage.report]\nfail_under = 100\n'


@pytest.mark.parametrize(
    "texts",
    [
        pytest.param({"pyproject.toml": GOOD}, id="the-module"),
        pytest.param({"pyproject.toml": GOOD.replace("simplibs.demo", "src/simplibs/demo")}, id="the-folder"),
        pytest.param({}, id="no-pyproject"),
        pytest.param({"pyproject.toml": "[[["}, id="unreadable"),
    ],
)
def test_nothing_is_found(texts: dict[str, str]) -> None:
    assert check_coverage_agrees(texts, "demo") == []


@pytest.mark.parametrize(
    ("text", "parts"),
    [
        pytest.param(GOOD.replace("demo", "other"), ["source"], id="another-package"),
        pytest.param(GOOD.replace("100", "90"), ["fail_under"], id="a-lower-floor"),
        pytest.param("", ["source", "fail_under"], id="no-coverage"),
        pytest.param('tool = "x"', ["source", "fail_under"], id="not-a-table"),
    ],
)
def test_a_difference_is_a_finding(text: str, parts: list[str]) -> None:
    (finding,) = check_coverage_agrees({"pyproject.toml": text}, "demo")

    assert finding["id"] == "coverage-differs:pyproject.toml"
    assert [part for part in ("source", "fail_under") if part in finding["message"]] == parts
