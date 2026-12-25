import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_legend_present import check_legend_present


@pytest.mark.parametrize("texts", [{}, {"CHANGELOG.md": "# Changelog\n\n## Legend\n"}])
def test_nothing_is_found(texts: dict[str, str]) -> None:
    assert check_legend_present(texts) == []


@pytest.mark.parametrize("text", ["# Changelog\n", "### Legend\n", "see the ## Legend\n"])
def test_a_missing_legend_is_a_finding(text: str) -> None:
    assert [finding["id"] for finding in check_legend_present({"CHANGELOG.md": text})] == ["legend-missing:CHANGELOG.md"]
