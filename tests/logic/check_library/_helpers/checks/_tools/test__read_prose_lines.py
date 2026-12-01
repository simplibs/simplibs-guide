import pytest

from simplibs.guide.logic.check_library._helpers.checks._tools._read_prose_lines import _read_prose_lines


def test_the_lines_come_with_their_numbers_counted_from_one() -> None:
    assert _read_prose_lines("a\nb\nc") == [(1, "a"), (2, "b"), (3, "c")]


def test_an_empty_text_has_one_empty_line() -> None:
    assert _read_prose_lines("") == [(1, "")]


def test_a_fenced_block_and_its_fence_lines_are_left_out_and_the_numbers_go_on() -> None:
    text = "a\n```python\n# not a heading\n```\nb"

    assert _read_prose_lines(text) == [(1, "a"), (5, "b")]


def test_a_block_fenced_with_tildes_is_left_out_too() -> None:
    assert _read_prose_lines("a\n~~~\nx\n~~~\nb") == [(1, "a"), (5, "b")]


def test_a_fence_closes_only_with_the_same_character() -> None:
    assert _read_prose_lines("```\n~~~\nstill code\n```\nb") == [(5, "b")]


def test_a_fence_of_four_backticks_is_not_closed_by_three() -> None:
    assert _read_prose_lines("````\n```\nstill code\n````\nb") == [(5, "b")]


def test_a_fence_closes_with_more_characters_than_it_opened_with() -> None:
    assert _read_prose_lines("```\nx\n`````\nb") == [(4, "b")]


def test_an_indented_fence_is_a_fence() -> None:
    assert _read_prose_lines("1. step\n\n    ```\n    x\n    ```\nb") == [(1, "1. step"), (2, ""), (6, "b")]


def test_a_fence_that_is_not_closed_runs_to_the_end() -> None:
    assert _read_prose_lines("a\n```\nb\nc") == [(1, "a")]


def test_three_backticks_inside_a_line_of_text_are_an_inline_code_span_and_no_fence() -> None:
    assert _read_prose_lines("```x``` is code\nb") == [(1, "```x``` is code"), (2, "b")]


@pytest.mark.parametrize("closing", ["```  ", "```\t"])
def test_a_closing_fence_may_have_spaces_after_it(closing: str) -> None:
    assert _read_prose_lines(f"```\nx\n{closing}\nb") == [(4, "b")]


def test_the_lines_are_cut_at_the_newline_character_only() -> None:
    assert _read_prose_lines("a\x0cb\nc") == [(1, "a\x0cb"), (2, "c")]
