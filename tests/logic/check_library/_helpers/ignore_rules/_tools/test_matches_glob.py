import pytest

from simplibs.guide.logic.check_library._helpers.ignore_rules._tools import matches_glob


@pytest.mark.parametrize(
    ("path", "pattern"),
    [
        pytest.param("README.md", "README.md", id="the-same-path"),
        pytest.param("docs/a.md", "docs/**", id="a-file-below-a-folder"),
        pytest.param("docs/x/y/a.md", "docs/**", id="a-file-deep-below-a-folder"),
        pytest.param("a/b", "a/**/b", id="no-folder-between"),
        pytest.param("a/x/y/b", "a/**/b", id="folders-between"),
        pytest.param("a.md", "**/*.md", id="a-name-in-the-root"),
        pytest.param("x/y/a.md", "**/*.md", id="a-name-at-any-depth"),
        pytest.param("a/b.md", "**", id="only-two-stars-is-every-file"),
        pytest.param("src/a.py", "src/*.py", id="a-star-inside-a-name"),
        pytest.param("a.py", "?.py", id="a-question-mark-is-one-character"),
        pytest.param("[a]", "[a]", id="brackets-are-themselves"),
        pytest.param("a(1).md", "a(1).md", id="parentheses-are-themselves"),
    ],
)
def test_a_path_that_fits_the_pattern_matches(path: str, pattern: str) -> None:
    assert matches_glob(path, pattern) is True


@pytest.mark.parametrize(
    ("path", "pattern"),
    [
        pytest.param("docs", "docs/**", id="the-folder-itself-is-no-file-below-it"),
        pytest.param("docsx/a.md", "docs/**", id="a-folder-with-a-longer-name"),
        pytest.param("x/docs/a.md", "docs/**", id="the-pattern-starts-at-the-root"),
        pytest.param("a.txt", "**/*.md", id="another-ending"),
        pytest.param("a/xb", "a/**/b", id="a-name-that-only-ends-like-the-last-segment"),
        pytest.param("src/x/a.py", "src/*.py", id="a-star-does-not-cross-a-slash"),
        pytest.param("ab.py", "?.py", id="a-question-mark-is-not-two-characters"),
        pytest.param("axb", "a.b", id="a-dot-is-a-dot-and-not-any-character"),
        pytest.param("a", "[a]", id="brackets-are-not-a-set"),
        pytest.param("README.md", "readme.md", id="the-case-counts"),
        pytest.param("a.md.txt", "*.md", id="the-whole-path-must-fit"),
        pytest.param("", "**", id="an-empty-path-has-nothing-below"),
    ],
)
def test_a_path_that_does_not_fit_the_pattern_does_not_match(path: str, pattern: str) -> None:
    assert matches_glob(path, pattern) is False
