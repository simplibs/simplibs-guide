import ast

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_bare_batch._tools import find_string_lines


def _lines(source: str) -> set[int]:
    return find_string_lines(ast.parse(source))


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        pytest.param('x = """\na\nb"""\n', {2, 3}, id="a-triple-quoted-string"),
        pytest.param("x = '''\na\n\nb\n'''\n", {2, 3, 4, 5}, id="an-empty-line-inside-belongs-to-the-string"),
        pytest.param('x = f"""\nHello {1}\n\n"""\n', {2, 3, 4}, id="an-f-string"),
        pytest.param('x = b"""\na\n"""\n', {2, 3}, id="a-bytes-literal"),
        pytest.param('def f():\n    """A\n\n    B\n    """\n    return 1\n', {3, 4, 5}, id="a-docstring-too"),
        pytest.param('x = 1\ny = """\na"""\nz = 2\n', {3}, id="the-lines-are-the-numbers-in-the-whole-text"),
        pytest.param('x = """\na\n"""\ny = """\nb\n"""\n', {2, 3, 5, 6}, id="two-strings"),
        pytest.param('x = "a\\\nb"\n', {2}, id="a-line-continued-with-a-backslash-inside-a-string"),
    ],
)
def test_the_lines_after_the_first_line_of_a_string_up_to_its_last(source: str, expected: set[int]) -> None:
    assert _lines(source) == expected


@pytest.mark.parametrize(
    "source",
    [
        pytest.param('x = "a"\n', id="a-string-on-one-line"),
        pytest.param('x = """a"""\n', id="a-triple-quoted-string-on-one-line"),
        pytest.param('x = f"{1}"\n', id="an-f-string-on-one-line"),
        pytest.param("x = [\n    1,\n    2,\n]\n", id="code-over-several-lines"),
        pytest.param("x = 1\n", id="no-string-at-all"),
        pytest.param("", id="an-empty-module"),
    ],
)
def test_what_is_not_a_string_over_several_lines_gives_nothing(source: str) -> None:
    assert _lines(source) == set()
