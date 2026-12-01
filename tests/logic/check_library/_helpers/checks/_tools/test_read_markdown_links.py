import pytest

from simplibs.guide.logic.check_library._helpers.checks._tools import read_markdown_links


def test_an_inline_link_gives_its_line_and_target() -> None:
    assert read_markdown_links("a\nsee [the guide](docs/a.md#top) now") == [(2, "docs/a.md#top")]


def test_an_image_is_a_link() -> None:
    assert read_markdown_links("![logo](img/logo.png)") == [(1, "img/logo.png")]


def test_the_links_of_a_line_come_in_order() -> None:
    assert read_markdown_links("[a](a.md) and [b](b.md)") == [(1, "a.md"), (1, "b.md")]


def test_a_badge_that_is_a_link_gives_both_targets() -> None:
    assert read_markdown_links("[![tests](https://x/badge.svg)](https://x/run)") == [(1, "https://x/badge.svg"), (1, "https://x/run")]


def test_a_title_after_the_target_is_not_part_of_it() -> None:
    assert read_markdown_links('[a](a.md "the title")') == [(1, "a.md")]


def test_a_target_in_angle_brackets_may_hold_spaces() -> None:
    assert read_markdown_links("[a](<my file.md>)") == [(1, "my file.md")]


def test_one_level_of_brackets_inside_a_target_is_part_of_it() -> None:
    assert read_markdown_links("[a](a_(b).md)") == [(1, "a_(b).md")]


def test_an_empty_target_is_read_as_empty() -> None:
    assert read_markdown_links("[a]()") == [(1, "")]


def test_a_link_with_only_an_anchor() -> None:
    assert read_markdown_links("[top](#top)") == [(1, "#top")]


def test_a_definition_is_a_link() -> None:
    assert read_markdown_links("text\n[id]: docs/a.md\n[other]: <b c.md> \"title\"") == [(2, "docs/a.md"), (3, "b c.md")]


def test_a_footnote_is_no_link() -> None:
    assert read_markdown_links("[^1]: a note with (parentheses)") == []


def test_a_link_in_an_inline_code_span_is_no_link() -> None:
    assert read_markdown_links("write `[a](a.md)` to link, or [b](b.md)") == [(1, "b.md")]


def test_a_link_in_a_span_with_two_backticks_is_no_link() -> None:
    assert read_markdown_links("``[a](a.md)`` and [b](b.md)") == [(1, "b.md")]


def test_the_code_in_the_text_of_a_link_does_not_hide_the_link() -> None:
    assert read_markdown_links("[`check`](docs/check.md)") == [(1, "docs/check.md")]


def test_a_link_in_a_fenced_block_is_no_link() -> None:
    assert read_markdown_links("```markdown\n[a](a.md)\n```\n[b](b.md)") == [(4, "b.md")]


def test_a_link_written_as_html_is_not_read() -> None:
    assert read_markdown_links('<a href="a.md">a</a> <img src="b.png">') == []


def test_a_text_without_links() -> None:
    assert read_markdown_links("just text (with brackets) and [square] ones") == []


@pytest.mark.parametrize("text", ["", "\n\n"])
def test_an_empty_text_has_no_links(text: str) -> None:
    assert read_markdown_links(text) == []
