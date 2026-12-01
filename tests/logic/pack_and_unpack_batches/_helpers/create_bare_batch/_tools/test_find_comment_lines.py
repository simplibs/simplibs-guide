import tokenize

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_bare_batch._tools import find_comment_lines


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        pytest.param("# a\nx = 1\n", {1}, id="a-comment-at-the-start"),
        pytest.param("x = 1\n# a\ny = 2\n", {2}, id="a-comment-between-code"),
        pytest.param("def f():\n    # a\n    return 1\n", {2}, id="an-indented-comment"),
        pytest.param("if x:\n\t# a\n\tpass\n", {2}, id="a-comment-indented-with-a-tab"),
        pytest.param("x = [\n    # a\n    1,\n]\n", {2}, id="a-comment-inside-an-open-bracket"),
        pytest.param("#!/usr/bin/env python\n# -*- coding: utf-8 -*-\nx = 1\n", {1, 2}, id="the-shebang-and-the-coding-line"),
        pytest.param("# type: ignore\nx = 1\n", {1}, id="a-type-comment-on-its-own-line"),
        pytest.param("# a\n# b\n# c\n", {1, 2, 3}, id="only-comments"),
        pytest.param("x = 1\n# end", {2}, id="a-comment-at-the-end-without-a-line-end"),
        pytest.param("#\nx = 1\n", {1}, id="a-bare-hash"),
    ],
)
def test_the_lines_that_hold_nothing_but_a_comment(text: str, expected: set[int]) -> None:
    assert find_comment_lines(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("x = 1  # a\n", id="a-comment-after-code"),
        pytest.param("x = 1 #a\ny = 2\n", id="a-comment-after-code-without-space"),
        pytest.param('s = "# not a comment"\n', id="a-hash-in-a-string"),
        pytest.param("s = '# not a comment'\n", id="a-hash-in-a-single-quoted-string"),
        pytest.param('s = """\n# not a comment\n"""\n', id="a-hash-line-in-a-triple-quoted-string"),
        pytest.param('s = f"""\n# not a comment {1}\n"""\n', id="a-hash-line-in-an-f-string"),
        pytest.param("x = 1\n", id="no-comment-at-all"),
        pytest.param("", id="an-empty-text"),
    ],
)
def test_what_is_not_a_line_of_a_comment_is_not_found(text: str) -> None:
    assert find_comment_lines(text) == set()


def test_the_numbers_start_from_one_and_are_the_numbers_of_the_lines() -> None:
    text = "\n\n# third line\n\nx = 1\n# sixth line\n"

    assert find_comment_lines(text) == {3, 6}


@pytest.mark.parametrize("text", ['x = """abc\n', "x = (1,\n"])
def test_a_text_that_cannot_be_tokenized_raises_the_error_of_the_tokenizer(text: str) -> None:
    with pytest.raises(tokenize.TokenError):
        find_comment_lines(text)
