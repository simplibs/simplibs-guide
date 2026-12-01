import ast

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_bare_batch._tools import layout_python_code


def _lay_out(source: str, *, dropped: tuple[int, ...] = (), protected: tuple[int, ...] = ()) -> list[str]:
    """Lay out the source with the given lines dropped (numbers from 1) and the given lines protected."""
    rows = [(number, line) for number, line in enumerate(source.split("\n"), 1) if number not in dropped]
    return layout_python_code(rows, set(protected), ast.parse(source))


def test_the_empty_lines_inside_code_go() -> None:
    assert _lay_out("x = 1\n\ny = 2\n\n\nz = 3\n") == ["x = 1", "y = 2", "z = 3"]


def test_a_line_of_spaces_is_an_empty_line_too() -> None:
    assert _lay_out("x = 1\n   \ny = 2\n") == ["x = 1", "y = 2"]


def test_a_protected_empty_line_stays() -> None:
    source = 'x = """\na\n\nb\n"""\n'

    assert _lay_out(source, protected=(2, 3, 4, 5)) == ['x = """', "a", "", "b", '"""']


def test_a_protected_line_that_is_not_empty_is_not_changed() -> None:
    assert _lay_out('x = """\n  a  \n"""\n', protected=(2, 3)) == ['x = """', "  a  ", '"""']


def test_one_empty_line_is_put_after_the_imports() -> None:
    assert _lay_out("import os\nimport sys\nx = 1\ny = 2\n") == ["import os", "import sys", "", "x = 1", "y = 2"]


def test_from_imports_count_as_imports_too() -> None:
    assert _lay_out("import os\nfrom pathlib import Path\nx = 1\n") == ["import os", "from pathlib import Path", "", "x = 1"]


def test_no_empty_line_is_put_when_there_is_nothing_after_the_imports() -> None:
    assert _lay_out("import os\nimport sys\n") == ["import os", "import sys"]


def test_no_empty_line_is_put_when_there_are_no_imports() -> None:
    assert _lay_out("x = 1\ny = 2\n") == ["x = 1", "y = 2"]


def test_an_empty_line_is_put_before_every_function_and_class_that_is_not_the_first_thing() -> None:
    source = "x = 1\ndef f():\n    pass\nclass A:\n    pass\nasync def g():\n    pass\n"

    assert _lay_out(source) == ["x = 1", "", "def f():", "    pass", "", "class A:", "    pass", "", "async def g():", "    pass"]


def test_no_empty_line_is_put_before_the_first_thing_even_when_it_is_a_function() -> None:
    assert _lay_out("def f():\n    pass\n") == ["def f():", "    pass"]


def test_a_function_right_after_the_imports_gets_one_empty_line_and_not_two() -> None:
    assert _lay_out("import os\ndef f():\n    pass\n") == ["import os", "", "def f():", "    pass"]


def test_the_empty_line_goes_before_the_decorator_and_not_between_the_decorator_and_the_function() -> None:
    source = "x = 1\n@decorator\n@another\ndef f():\n    pass\n"

    assert _lay_out(source) == ["x = 1", "", "@decorator", "@another", "def f():", "    pass"]


def test_methods_and_inner_functions_get_no_empty_line() -> None:
    source = "class A:\n    def f(self):\n        def g():\n            pass\n\n        return g\n\n    def h(self):\n        pass\n"

    assert _lay_out(source) == ["class A:", "    def f(self):", "        def g():", "            pass", "        return g", "    def h(self):", "        pass"]


def test_a_thing_whose_lines_are_all_gone_is_not_counted() -> None:
    # The function on lines 2-3 is dropped, so `x` is the first thing after the import and the break goes before it.
    source = "import os\ndef f():\n    pass\nx = 1\n"

    assert _lay_out(source, dropped=(2, 3)) == ["import os", "", "x = 1"]


def test_a_function_that_is_the_first_thing_left_gets_no_empty_line_even_when_it_was_not_the_first_in_the_text() -> None:
    # The assignment on line 1 is dropped, so the function is the first thing that is left.
    source = "x = 1\ndef f():\n    pass\n"

    assert _lay_out(source, dropped=(1,)) == ["def f():", "    pass"]


def test_the_result_is_a_list_of_lines_with_no_line_end_and_no_empty_line_at_the_start_or_the_end() -> None:
    result = _lay_out("\n\nimport os\n\nx = 1\n\n\n")

    assert result == ["import os", "", "x = 1"]
    assert all("\n" not in line for line in result)


def test_nothing_is_left_when_every_line_is_dropped() -> None:
    assert _lay_out("x = 1\ny = 2\n", dropped=(1, 2, 3)) == []


@pytest.mark.parametrize("source", ["", "\n", "\n\n"])
def test_an_empty_source_gives_no_lines(source: str) -> None:
    assert _lay_out(source) == []
