import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches._helpers.plan_batch import split_batch


def test_every_marker_starts_a_block_in_the_order_of_the_text() -> None:
    assert split_batch("# >>> b.txt\n1\n# >>> a.txt\n2\n") == [("b.txt", "1"), ("a.txt", "2")]


def test_the_text_before_the_first_marker_belongs_to_no_block() -> None:
    assert split_batch("a preface\nmore of it\n# >>> a.txt\n1\n") == [("a.txt", "1")]


def test_the_empty_lines_around_a_content_are_cut_off() -> None:
    assert split_batch("# >>> a.txt\n\n\nx\n\n\n# >>> b.txt\ny\n") == [("a.txt", "x"), ("b.txt", "y")]


def test_the_empty_lines_inside_a_content_and_the_spaces_at_its_start_stay() -> None:
    assert split_batch("# >>> a.txt\n    indented\n\nlast\n") == [("a.txt", "    indented\n\nlast")]


def test_the_last_block_needs_no_newline_at_the_end() -> None:
    assert split_batch("# >>> a.txt\nx") == [("a.txt", "x")]


def test_a_marker_without_lines_under_it_is_an_empty_content() -> None:
    assert split_batch("# >>> a.txt\n# >>> b.txt\n") == [("a.txt", ""), ("b.txt", "")]


def test_a_marker_at_the_very_end_is_an_empty_content() -> None:
    assert split_batch("# >>> a.txt") == [("a.txt", "")]


def test_a_line_that_only_looks_like_a_marker_stays_in_the_content() -> None:
    assert split_batch("# >>> a.txt\n#>>> x\n  # >>> y\n") == [("a.txt", "#>>> x\n  # >>> y")]


def test_the_path_is_given_as_it_was_written_without_the_spaces_after_it() -> None:
    assert split_batch("# >>> ./src\\a.py   \nx\n") == [("./src\\a.py", "x")]


def test_the_line_ends_of_windows_do_not_stay_on_the_edges_of_a_content() -> None:
    assert split_batch("# >>> a.txt\r\nx\r\ny\r\n\r\n# >>> b.txt\r\nz\r\n") == [("a.txt", "x\r\ny"), ("b.txt", "z")]


@pytest.mark.parametrize("text", ["", "\n", "only a preface\n", "#>>> a.txt\nx\n", "# >>>\nx\n"])
def test_a_text_with_no_marker_is_refused(text: str) -> None:
    with pytest.raises(GuideError) as caught:
        split_batch(text)

    assert caught.value.error_name == "GUIDE_BATCH_EMPTY_ERROR"
