import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_version_agrees import check_version_agrees


PYPROJECT = '[project]\nname = "simplibs-demo"\nversion = "0.1.0"\n'
CHANGELOG = "# Changelog\n\n## [0.1.0] - 2026-01-31\n\n- first release\n"


def findings_of(texts: dict[str, str]) -> list[tuple[str, str]]:
    return [(finding["path"], finding["message"]) for finding in check_version_agrees(texts)]


def test_the_same_version_gives_nothing() -> None:
    assert check_version_agrees({"pyproject.toml": PYPROJECT, "CHANGELOG.md": CHANGELOG}) == []


def test_a_different_version_is_a_finding_on_the_changelog_that_names_both() -> None:
    texts = {"pyproject.toml": PYPROJECT.replace("0.1.0", "0.2.0"), "CHANGELOG.md": CHANGELOG}

    assert check_version_agrees(texts) == [
        {
            "id": "version-differs:CHANGELOG.md",
            "check": "version-differs",
            "path": "CHANGELOG.md",
            "message": "the newest release is '0.1.0', but `version` in pyproject.toml is '0.2.0'",
        }
    ]


def test_the_newest_release_is_the_first_heading() -> None:
    changelog = "## [0.2.0] - 2027-01-01\n\n## [0.1.0] - 2026-01-31\n"

    assert check_version_agrees({"pyproject.toml": PYPROJECT.replace("0.1.0", "0.2.0"), "CHANGELOG.md": changelog}) == []
    assert findings_of({"pyproject.toml": PYPROJECT, "CHANGELOG.md": changelog}) == [
        ("CHANGELOG.md", "the newest release is '0.2.0', but `version` in pyproject.toml is '0.1.0'")
    ]


def test_a_release_that_has_no_date_yet_is_still_compared() -> None:
    assert check_version_agrees({"pyproject.toml": PYPROJECT, "CHANGELOG.md": "## [0.1.0] - \n"}) == []


def test_a_version_that_is_written_a_little_differently_is_a_different_version() -> None:
    texts = {"pyproject.toml": PYPROJECT, "CHANGELOG.md": "## [v0.1.0] - 2026-01-31\n"}

    assert findings_of(texts) == [("CHANGELOG.md", "the newest release is 'v0.1.0', but `version` in pyproject.toml is '0.1.0'")]


@pytest.mark.parametrize(
    "texts",
    [
        pytest.param({}, id="no-files"),
        pytest.param({"pyproject.toml": PYPROJECT}, id="no-changelog"),
        pytest.param({"CHANGELOG.md": CHANGELOG}, id="no-pyproject"),
    ],
)
def test_a_file_that_is_missing_is_the_business_of_another_check(texts: dict[str, str]) -> None:
    assert check_version_agrees(texts) == []


def test_a_pyproject_that_is_not_toml_is_a_finding_on_the_pyproject() -> None:
    assert findings_of({"pyproject.toml": "a = = 1", "CHANGELOG.md": CHANGELOG}) == [
        ("pyproject.toml", "the file cannot be read as TOML")
    ]


def test_a_changelog_without_a_release_heading_is_a_finding_on_the_changelog() -> None:
    assert findings_of({"pyproject.toml": PYPROJECT, "CHANGELOG.md": "# Changelog\n\nnothing yet\n"}) == [
        ("CHANGELOG.md", "there is no release heading like `## [0.1.0] - 2026-01-31`")
    ]


def test_the_pyproject_is_read_before_the_changelog_so_one_problem_is_reported_at_a_time() -> None:
    assert findings_of({"pyproject.toml": "a = = 1", "CHANGELOG.md": "nothing"}) == [("pyproject.toml", "the file cannot be read as TOML")]


@pytest.mark.parametrize(
    "pyproject",
    [
        pytest.param("", id="an-empty-file"),
        pytest.param('[project]\nname = "x"\n', id="no-version"),
        pytest.param('project = "x"\n', id="project-is-a-text"),
        pytest.param("project = 5\n", id="project-is-a-number"),
        pytest.param('project = ["a"]\n', id="project-is-a-list"),
    ],
)
def test_a_pyproject_without_a_version_is_a_finding_that_says_none_and_does_not_crash(pyproject: str) -> None:
    assert findings_of({"pyproject.toml": pyproject, "CHANGELOG.md": CHANGELOG}) == [
        ("CHANGELOG.md", "the newest release is '0.1.0', but `version` in pyproject.toml is None")
    ]


def test_a_version_that_is_not_a_text_is_shown_as_it_is_written() -> None:
    texts = {"pyproject.toml": "[project]\nversion = 1\n", "CHANGELOG.md": CHANGELOG}

    assert findings_of(texts) == [("CHANGELOG.md", "the newest release is '0.1.0', but `version` in pyproject.toml is 1")]


def test_the_texts_are_not_changed() -> None:
    texts = {"pyproject.toml": PYPROJECT, "CHANGELOG.md": CHANGELOG}

    check_version_agrees(texts)

    assert texts == {"pyproject.toml": PYPROJECT, "CHANGELOG.md": CHANGELOG}
