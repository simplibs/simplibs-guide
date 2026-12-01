import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._tools import make_batch_block
from simplibs.guide.logic.pack_and_unpack_batches._helpers.plan_batch import split_batch


def test_the_block_is_the_marker_line_and_the_content_with_one_line_end() -> None:
    assert make_batch_block("src/a.py", "print(1)\n") == "# >>> src/a.py\nprint(1)\n"


def test_a_content_without_a_line_end_at_the_end_gets_one() -> None:
    assert make_batch_block("a.txt", "x") == "# >>> a.txt\nx\n"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        pytest.param("x\n\n\n", "# >>> a.txt\nx\n", id="the-empty-lines-at-the-end-go"),
        pytest.param("\n\nx\n", "# >>> a.txt\nx\n", id="the-empty-lines-at-the-start-go"),
        pytest.param("\n\nx\n\n\n", "# >>> a.txt\nx\n", id="the-empty-lines-around-go"),
        pytest.param("a\n\nb\n", "# >>> a.txt\na\n\nb\n", id="the-empty-line-inside-stays"),
        pytest.param("  x\n", "# >>> a.txt\n  x\n", id="the-spaces-at-the-start-of-the-first-line-stay"),
        pytest.param(" \n", "# >>> a.txt\n \n", id="a-line-of-spaces-is-a-content-and-no-empty-line"),
    ],
)
def test_the_empty_lines_around_the_content_go_and_what_is_inside_stays(text: str, expected: str) -> None:
    assert make_batch_block("a.txt", text) == expected


@pytest.mark.parametrize("text", ["", "\n", "\n\n\n"])
def test_an_empty_content_is_only_the_marker_line(text: str) -> None:
    assert make_batch_block("src/pkg/py.typed", text) == "# >>> src/pkg/py.typed\n"


def test_a_blank_line_can_be_put_under_the_marker() -> None:
    assert make_batch_block("a.txt", "x\n", blank_under_marker=True) == "# >>> a.txt\n\nx\n"


def test_no_blank_line_is_put_under_the_marker_by_default() -> None:
    assert make_batch_block("a.txt", "x\n", blank_under_marker=False) == make_batch_block("a.txt", "x\n")


def test_an_empty_content_gets_no_blank_line_even_when_it_is_asked_for() -> None:
    assert make_batch_block("py.typed", "", blank_under_marker=True) == "# >>> py.typed\n"


def test_the_path_is_written_as_it_was_given() -> None:
    assert make_batch_block("docs/my guide/a b.md", "x") == "# >>> docs/my guide/a b.md\nx\n"


@pytest.mark.parametrize("blank_under_marker", [False, True])
@pytest.mark.parametrize("text", ["x\n", "a\n\n    b\n", "  indented\nlast", "", "line\r\nwith cr"])
def test_the_block_is_read_back_by_split_batch_as_the_same_file(text: str, blank_under_marker: bool) -> None:
    block = make_batch_block("a.txt", text, blank_under_marker=blank_under_marker)

    assert split_batch(block) == [("a.txt", text.strip("\n"))]


def test_two_blocks_one_after_another_are_read_back_as_two_files() -> None:
    batch = make_batch_block("a.txt", "1\n") + make_batch_block("empty", "") + make_batch_block("b.txt", "2\n")

    assert split_batch(batch) == [("a.txt", "1"), ("empty", ""), ("b.txt", "2")]
