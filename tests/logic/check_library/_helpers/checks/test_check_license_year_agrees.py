import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_license_year_agrees import check_license_year_agrees


LICENSE = "MIT License\n\nCopyright (c) 2026 Dalibor Sova\n"
CHANGELOG = "# Changelog\n\n## [0.1.0] - 2026-01-31\n\n- first release\n"


def test_the_same_year_gives_nothing() -> None:
    assert check_license_year_agrees({"LICENSE": LICENSE, "CHANGELOG.md": CHANGELOG}) == []


def test_a_different_year_is_a_finding_that_names_both() -> None:
    texts = {"LICENSE": "Copyright (c) 2025 A\n", "CHANGELOG.md": CHANGELOG}

    assert check_license_year_agrees(texts) == [
        {
            "id": "license-year-differs:LICENSE",
            "check": "license-year-differs",
            "path": "LICENSE",
            "message": "the year is 2025, but the first release is dated 2026",
        }
    ]


def test_a_licence_without_the_line_of_the_year_is_a_finding() -> None:
    findings = check_license_year_agrees({"LICENSE": "MIT License\n\nPermission is hereby granted\n", "CHANGELOG.md": CHANGELOG})

    assert [finding["message"] for finding in findings] == ["there is no line `Copyright (c) <year>`"]


def test_the_year_of_the_first_release_stays_when_later_releases_come() -> None:
    changelog = "## [0.2.0] - 2027-03-03\n\n## [0.1.0] - 2026-01-31\n"

    assert check_license_year_agrees({"LICENSE": LICENSE, "CHANGELOG.md": changelog}) == []


def test_the_year_of_the_newest_release_in_the_licence_is_a_finding() -> None:
    changelog = "## [0.2.0] - 2027-03-03\n\n## [0.1.0] - 2026-01-31\n"

    findings = check_license_year_agrees({"LICENSE": "Copyright (c) 2027 A\n", "CHANGELOG.md": changelog})

    assert [finding["message"] for finding in findings] == ["the year is 2027, but the first release is dated 2026"]


def test_a_newer_release_without_a_date_does_not_hide_the_first_one() -> None:
    changelog = "## [0.2.0] - \n\n## [0.1.0] - 2026-01-31\n"

    findings = check_license_year_agrees({"LICENSE": "Copyright (c) 2025 A\n", "CHANGELOG.md": changelog})

    assert [finding["message"] for finding in findings] == ["the year is 2025, but the first release is dated 2026"]


@pytest.mark.parametrize(
    "texts",
    [
        pytest.param({"CHANGELOG.md": CHANGELOG}, id="no-licence"),
        pytest.param({"LICENSE": LICENSE}, id="no-changelog"),
        pytest.param({}, id="neither"),
        pytest.param({"LICENSE": LICENSE, "CHANGELOG.md": "# Changelog\n\nnothing yet\n"}, id="no-release-heading"),
        pytest.param({"LICENSE": LICENSE, "CHANGELOG.md": "## [0.1.0] - \n"}, id="a-release-without-a-date"),
        pytest.param({"LICENSE": LICENSE, "CHANGELOG.md": "## [0.1.0] - YYYY-MM-DD\n"}, id="a-release-with-a-placeholder-for-the-date"),
        pytest.param({"LICENSE": "Copyright (c) YYYY", "CHANGELOG.md": "## [0.1.0] - \n"}, id="nothing-to-compare-even-with-a-bad-licence"),
    ],
)
def test_when_there_is_nothing_to_compare_nothing_is_found(texts: dict[str, str]) -> None:
    assert check_license_year_agrees(texts) == []


def test_other_files_are_not_looked_at() -> None:
    texts = {"LICENSE": LICENSE, "CHANGELOG.md": CHANGELOG, "README.md": "Copyright (c) 1999 Someone", "docs/LICENSE": "Copyright (c) 1999 Someone"}

    assert check_license_year_agrees(texts) == []


def test_a_licence_with_a_later_year_than_the_release_is_a_finding_too() -> None:
    texts = {"LICENSE": "Copyright (c) 2027 A\n", "CHANGELOG.md": CHANGELOG}

    findings = check_license_year_agrees(texts)

    assert [finding["message"] for finding in findings] == ["the year is 2027, but the first release is dated 2026"]
