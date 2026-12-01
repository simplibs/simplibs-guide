from simplibs.guide.logic.check_library._helpers.checks._tools import read_heading_anchors


def test_the_anchor_of_every_heading_is_read() -> None:
    assert read_heading_anchors("# Title\n\n## Two words\n\n### `code`\n") == {"title", "two-words", "code"}


def test_a_text_without_headings_has_no_anchors() -> None:
    assert read_heading_anchors("just text\n\n- a list\n") == set()


def test_a_second_heading_with_the_same_anchor_gets_a_number() -> None:
    assert read_heading_anchors("## Example\n\n## Example\n\n## Example\n") == {"example", "example-1", "example-2"}


def test_a_heading_in_a_fenced_block_is_no_heading() -> None:
    assert read_heading_anchors("# Real\n\n```python\n# a comment\n```\n") == {"real"}


def test_a_heading_with_an_emoji_keeps_the_hyphen_in_front() -> None:
    assert read_heading_anchors("## 🧭 Table of Contents\n") == {"-table-of-contents"}


def test_closing_signs_of_a_heading_are_not_part_of_it() -> None:
    assert read_heading_anchors("## Title ##\n") == {"title"}


def test_a_heading_may_be_indented_by_up_to_three_spaces() -> None:
    assert read_heading_anchors("   # Three\n    # Four spaces is code\n") == {"three"}


def test_a_hash_without_a_space_is_no_heading() -> None:
    assert read_heading_anchors("#hashtag\n") == set()


def test_seven_hashes_are_no_heading() -> None:
    assert read_heading_anchors("####### Too deep\n") == set()


def test_an_id_and_a_name_written_in_html_are_anchors() -> None:
    assert read_heading_anchors('<a id="top"></a>\n<a name="old-place"></a>\n') == {"top", "old-place"}


def test_an_id_in_a_fenced_block_is_not_an_anchor() -> None:
    assert read_heading_anchors('```html\n<a id="shown"></a>\n```\n') == set()


def test_a_link_in_a_heading_keeps_its_text() -> None:
    assert read_heading_anchors("## See [the guide](a.md)\n") == {"see-the-guide"}
