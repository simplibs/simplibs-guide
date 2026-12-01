import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_no_placeholders_left import check_no_placeholders_left


def test_a_placeholder_in_the_readme_is_a_finding_with_the_count_and_the_first_line() -> None:
    texts = {"README.md": "# <library name>\n\nBy <author>.\n"}

    assert check_no_placeholders_left(texts) == [
        {
            "id": "placeholder-left:README.md",
            "check": "placeholder-left",
            "path": "README.md",
            "message": "2 x `<PLACEHOLDER>`, the first on line 1: '# <library name>'",
        }
    ]


def test_a_placeholder_in_the_changelog_is_a_finding_too() -> None:
    findings = check_no_placeholders_left({"CHANGELOG.md": "## [0.1.0] - 2026-01-31\n- <what changed>\n"})

    assert [finding["path"] for finding in findings] == ["CHANGELOG.md"]


def test_both_documents_have_their_own_finding() -> None:
    texts = {"README.md": "<x>", "CHANGELOG.md": "<y>"}

    assert [finding["path"] for finding in check_no_placeholders_left(texts)] == ["README.md", "CHANGELOG.md"]


@pytest.mark.parametrize("path", ["docs/guide.md", "src/simplibs/demo/__init__.py", "LICENSE", "docs/README.md"])
def test_a_placeholder_in_any_other_file_is_meant_and_is_not_found(path: str) -> None:
    assert check_no_placeholders_left({path: "write <the name> here"}) == []


def test_the_html_that_a_readme_really_uses_is_not_a_placeholder() -> None:
    text = "<p align=\"center\">x</p>\n<details>\n<summary>more</summary>\n</details>\n<br>\n<img src=\"a.png\">\n"

    assert check_no_placeholders_left({"README.md": text}) == []


def test_no_texts_give_nothing() -> None:
    assert check_no_placeholders_left({}) == []
