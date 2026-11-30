import pytest

from simplibs.guide.exceptions._helpers import build_error_message


# What is written, by the parts that are given: (value, expected, how_to_fix) -> the lines under the first one
CASES = [
    pytest.param(None, None, (), "A_ERROR: It broke.", id="the-first-line-only"),
    pytest.param("abc", None, (), "A_ERROR: It broke.\n  value:      'abc'", id="a-value"),
    pytest.param(None, "a name", (), "A_ERROR: It broke.\n  expected:   a name", id="what-was-expected"),
    pytest.param(None, None, ("Try again.",), "A_ERROR: It broke.\n  how to fix:\n    - Try again.", id="one-step"),
    pytest.param(
        None, None, ("Try again.", "Ask for help."),
        "A_ERROR: It broke.\n  how to fix:\n    - Try again.\n    - Ask for help.",
        id="two-steps",
    ),
    pytest.param(
        "abc", "a name", ("Try again.",),
        "A_ERROR: It broke.\n  value:      'abc'\n  expected:   a name\n  how to fix:\n    - Try again.",
        id="every-part-in-its-order",
    ),
]


@pytest.mark.parametrize(("value", "expected", "how_to_fix", "text"), CASES)
def test_only_the_filled_parts_are_written(value: object, expected: str | None, how_to_fix: tuple[str, ...], text: str) -> None:
    assert build_error_message("A_ERROR", "It broke.", value, expected, how_to_fix) == text


# A value that is falsy is still a value: only `None` means "there is none to show"
FALSY_VALUES = [
    pytest.param(0, "0", id="zero"),
    pytest.param("", "''", id="empty-text"),
    pytest.param(False, "False", id="false"),
    pytest.param([], "[]", id="empty-list"),
    pytest.param((), "()", id="empty-tuple"),
]


@pytest.mark.parametrize(("value", "shown"), FALSY_VALUES)
def test_a_falsy_value_is_shown(value: object, shown: str) -> None:
    assert build_error_message("A_ERROR", "It broke.", value, None, ()) == f"A_ERROR: It broke.\n  value:      {shown}"


def test_an_empty_expected_is_left_out() -> None:
    assert build_error_message("A_ERROR", "It broke.", None, "", ()) == "A_ERROR: It broke."


def test_the_value_is_shown_with_its_quotes_so_an_edge_space_is_seen() -> None:
    assert build_error_message("A_ERROR", "It broke.", "abc ", None, ()) == "A_ERROR: It broke.\n  value:      'abc '"


def test_a_path_is_shown_as_repr_with_its_backslashes_doubled() -> None:
    text = build_error_message("A_ERROR", "It broke.", "C:\\my folder\\x", None, ())

    assert text == "A_ERROR: It broke.\n  value:      'C:\\\\my folder\\\\x'"


def test_a_value_that_is_not_a_text_is_shown_as_it_is_written_in_code() -> None:
    assert build_error_message("A_ERROR", "It broke.", ("a", 1), None, ()) == "A_ERROR: It broke.\n  value:      ('a', 1)"


def test_the_message_has_no_line_end_at_the_end() -> None:
    assert not build_error_message("A_ERROR", "It broke.", "abc", "x", ("y",)).endswith("\n")


def test_it_gives_the_same_text_every_time() -> None:
    first = build_error_message("A_ERROR", "It broke.", "abc", "x", ("y",))

    assert build_error_message("A_ERROR", "It broke.", "abc", "x", ("y",)) == first
