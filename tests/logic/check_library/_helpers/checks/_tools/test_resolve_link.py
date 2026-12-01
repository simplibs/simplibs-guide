import pytest

from simplibs.guide.logic.check_library._helpers.checks._tools import resolve_link


@pytest.mark.parametrize(
    ("source", "target", "expected"),
    [
        pytest.param("README.md", "docs/a.md", ("docs/a.md", ""), id="a-file-below-the-folder-of-the-source"),
        pytest.param("docs/a.md", "b.md", ("docs/b.md", ""), id="a-file-next-to-the-source"),
        pytest.param("docs/a.md", "./b.md", ("docs/b.md", ""), id="a-dot-is-the-same-folder"),
        pytest.param("docs/src/a.md", "../../README.md", ("README.md", ""), id="two-steps-up"),
        pytest.param("docs/a.md", "../README.md#usage", ("README.md", "usage"), id="a-file-with-an-anchor"),
        pytest.param("docs/a.md", "#top", ("docs/a.md", "top"), id="only-an-anchor-is-the-same-file"),
        pytest.param("docs/a.md", "#", ("docs/a.md", ""), id="an-empty-anchor"),
        pytest.param("docs/a.md", "src/", ("docs/src", ""), id="a-folder-with-a-slash"),
        pytest.param("docs/a.md", "..", ("", ""), id="the-library-folder-is-an-empty-path"),
        pytest.param("docs/a.md", "../", ("", ""), id="the-library-folder-with-a-slash"),
        pytest.param("docs/a.md", "/README.md", ("README.md", ""), id="a-leading-slash-starts-at-the-library-folder"),
        pytest.param("docs/a.md", "my%20file.md#a%20b", ("docs/my file.md", "a b"), id="percent-signs-are-undone"),
        pytest.param("docs/a.md", "b.md?raw=1#x", ("docs/b.md", "x"), id="a-query-goes-off"),
        pytest.param("docs/a.md", "x/../b.md", ("docs/b.md", ""), id="an-up-step-inside"),
    ],
)
def test_a_target_is_turned_into_a_path_and_an_anchor(source: str, target: str, expected: tuple[str, str]) -> None:
    assert resolve_link(source, target) == expected


@pytest.mark.parametrize(
    ("source", "target", "path"),
    [
        pytest.param("README.md", "../x.md", "../x.md", id="up-from-the-root"),
        pytest.param("docs/a.md", "../../x.md", "../x.md", id="up-past-the-root"),
        pytest.param("docs/a.md", "../..", "..", id="the-folder-above-the-library"),
    ],
)
def test_a_target_that_leaves_the_library_keeps_its_leading_up_step(source: str, target: str, path: str) -> None:
    assert resolve_link(source, target) == (path, "")


@pytest.mark.parametrize(
    "target",
    [
        pytest.param("", id="empty"),
        pytest.param("https://example.com/a", id="https"),
        pytest.param("http://example.com", id="http"),
        pytest.param("mailto:a@b.cz", id="mailto"),
        pytest.param("//example.com/a", id="no-scheme-two-slashes"),
        pytest.param("tel:+420123", id="tel"),
        pytest.param("C:/x/a.md", id="a-drive"),
    ],
)
def test_an_empty_target_and_an_address_outside_the_library_are_not_looked_up(target: str) -> None:
    assert resolve_link("docs/a.md", target) is None


def test_a_name_with_a_colon_after_a_slash_is_a_path() -> None:
    assert resolve_link("docs/a.md", "x/a:b.md") == ("docs/x/a:b.md", "")
