import ast

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_bare_batch._tools import find_python_docstrings


def _found(source: str) -> list[tuple[int, int, bool]]:
    """The docstrings of the source as (first line, last line, only statement), in the order of their lines."""
    return sorted((expression.lineno, expression.end_lineno or 0, only) for expression, only in find_python_docstrings(ast.parse(source)))


def test_the_docstring_of_a_module_is_found_and_is_never_the_only_statement() -> None:
    assert _found('"""Doc."""\n') == [(1, 1, False)]


def test_the_docstring_of_a_function_with_a_body_is_found_and_is_not_the_only_statement() -> None:
    assert _found('def f():\n    """Doc."""\n    return 1\n') == [(2, 2, False)]


def test_the_docstring_that_is_the_only_statement_of_a_function_is_marked() -> None:
    assert _found('def f():\n    """Doc."""\n') == [(2, 2, True)]


def test_the_docstring_that_is_the_only_statement_of_a_class_is_marked() -> None:
    assert _found('class A:\n    """Doc."""\n') == [(2, 2, True)]


def test_the_docstring_of_a_class_with_a_body_is_found_and_is_not_the_only_statement() -> None:
    assert _found('class A:\n    """Doc."""\n    x = 1\n') == [(2, 2, False)]


def test_the_docstring_of_an_async_function_is_found() -> None:
    assert _found('async def f():\n    """Doc."""\n') == [(2, 2, True)]


def test_a_docstring_over_several_lines_gives_its_first_and_its_last_line() -> None:
    assert _found('def f():\n    """One.\n\n    Two.\n    """\n    return 1\n') == [(2, 5, False)]


@pytest.mark.parametrize("quotes", ['"""', "'''", '"', "'"])
def test_the_quotes_make_no_difference(quotes: str) -> None:
    assert _found(f"def f():\n    {quotes}Doc.{quotes}\n    return 1\n") == [(2, 2, False)]


def test_the_docstrings_of_the_module_the_class_and_the_methods_and_the_nested_functions_are_all_found() -> None:
    source = (
        '"""Module."""\n'
        "\n"
        "class A:\n"
        '    """Class."""\n'
        "\n"
        "    def m(self):\n"
        '        """Method."""\n'
        "\n"
        "        def inner():\n"
        '            """Inner."""\n'
        "\n"
        "        return inner\n"
    )

    assert _found(source) == [(1, 1, False), (4, 4, False), (7, 7, False), (10, 10, True)]


def test_the_expression_holds_the_text_of_the_docstring() -> None:
    found = find_python_docstrings(ast.parse('def f():\n    """Doc."""\n'))

    assert len(found) == 1
    expression, _ = found[0]
    assert isinstance(expression, ast.Expr)
    assert isinstance(expression.value, ast.Constant)
    assert expression.value.value == "Doc."


@pytest.mark.parametrize(
    "source",
    [
        pytest.param('def f():\n    x = 1\n    """Not a docstring."""\n', id="a-string-that-is-not-the-first-statement"),
        pytest.param('x = 1\n"""Not a docstring."""\n', id="a-string-after-code-in-a-module"),
        pytest.param('def f():\n    b"""Bytes."""\n', id="a-bytes-literal"),
        pytest.param('def f():\n    f"""An {1} f-string."""\n', id="an-f-string"),
        pytest.param('def f():\n    x = """Data."""\n', id="a-string-that-is-assigned"),
        pytest.param('if x:\n    """Not an owner."""\n', id="a-string-in-an-if-block"),
        pytest.param("def f():\n    return 1\n", id="a-function-without-a-docstring"),
        pytest.param("", id="an-empty-module"),
    ],
)
def test_a_string_that_is_no_docstring_is_not_found(source: str) -> None:
    assert _found(source) == []
