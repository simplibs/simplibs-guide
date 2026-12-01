import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_no_comments_left import check_no_comments_left


def test_a_comment_in_the_readme_is_a_finding_with_the_count_and_the_first_line() -> None:
    texts = {"README.md": "# Title\n<!-- write the intro -->\ntext\n<!-- and more -->\n"}

    assert check_no_comments_left(texts) == [
        {
            "id": "comment-left:README.md",
            "check": "comment-left",
            "path": "README.md",
            "message": "2 x HTML comment(s) `<!--`, the first on line 2: '<!-- write the intro -->'",
        }
    ]


def test_a_comment_in_the_changelog_is_a_finding_too() -> None:
    findings = check_no_comments_left({"CHANGELOG.md": "## [0.1.0] - 2026-01-31\n<!-- list the changes -->\n"})

    assert [finding["path"] for finding in findings] == ["CHANGELOG.md"]


def test_both_documents_have_their_own_finding() -> None:
    texts = {"README.md": "<!-- a -->", "CHANGELOG.md": "<!-- b -->"}

    assert [finding["path"] for finding in check_no_comments_left(texts)] == ["README.md", "CHANGELOG.md"]


@pytest.mark.parametrize("path", ["docs/guide.md", "src/simplibs/demo/__init__.py", "LICENSE", "readme.md", "docs/README.md"])
def test_a_comment_in_any_other_file_is_meant_and_is_not_found(path: str) -> None:
    assert check_no_comments_left({path: "<!-- a comment that is meant -->"}) == []


def test_documents_without_a_comment_give_nothing() -> None:
    assert check_no_comments_left({"README.md": "# Title\n\ntext\n", "CHANGELOG.md": "## [0.1.0] - 2026-01-31\n"}) == []


def test_no_texts_give_nothing() -> None:
    assert check_no_comments_left({}) == []
