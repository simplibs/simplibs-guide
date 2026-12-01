import pytest

from simplibs.guide.logic.check_library._helpers.checks._constants import RELEASE_HEADING_PATTERN


@pytest.mark.parametrize(
    ("text", "version", "year"),
    [
        pytest.param("## [0.1.0] - 2026-01-31", "0.1.0", "2026", id="a-dated-release"),
        pytest.param("## [1.2.3] - 1999-12-01\n", "1.2.3", "1999", id="a-line-end"),
        pytest.param("## [0.1.0] - ", "0.1.0", None, id="the-date-not-written-yet"),
        pytest.param("## [0.1.0] - YYYY-MM-DD", "0.1.0", None, id="a-placeholder-date"),
        pytest.param("## [0.1.0] - 2026-1-1", "0.1.0", None, id="a-date-that-is-not-iso"),
        pytest.param("## [1.0.0-rc.1] - 2026-02-02", "1.0.0-rc.1", "2026", id="a-pre-release"),
        pytest.param("# A title\n\n## [0.2.0] - 2027-05-05\n\n## [0.1.0] - 2026-01-31", "0.2.0", "2027", id="the-newest-stands-first"),
        pytest.param("intro\n## [0.1.0] - 2026-01-31", "0.1.0", "2026", id="not-in-the-first-line"),
    ],
)
def test_the_version_and_the_year_of_the_first_release_heading(text: str, version: str, year: str | None) -> None:
    match = RELEASE_HEADING_PATTERN.search(text)

    assert match is not None
    assert match.groups() == (version, year)


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("", id="empty"),
        pytest.param("## [Unreleased]", id="unreleased-without-a-date"),
        pytest.param("### [0.1.0] - 2026-01-31", id="a-heading-of-the-third-level"),
        pytest.param("# [0.1.0] - 2026-01-31", id="a-heading-of-the-first-level"),
        pytest.param(" ## [0.1.0] - 2026-01-31", id="a-space-before-the-hashes"),
        pytest.param("## 0.1.0 - 2026-01-31", id="no-square-brackets"),
        pytest.param("## [] - 2026-01-31", id="an-empty-version"),
        pytest.param("## [0.1.0] 2026-01-31", id="no-hyphen"),
        pytest.param("text ## [0.1.0] - 2026-01-31", id="not-at-the-start-of-a-line"),
    ],
)
def test_what_is_not_a_heading_of_a_release_is_not_found(text: str) -> None:
    assert RELEASE_HEADING_PATTERN.search(text) is None
