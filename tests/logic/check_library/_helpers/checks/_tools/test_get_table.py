import pytest

from simplibs.guide.logic.check_library._helpers.checks._tools.get_table import get_table


def test_a_nested_table_is_given() -> None:
    assert get_table({"a": {"b": {"c": 1}}}, "a", "b") == {"c": 1}


@pytest.mark.parametrize("data", [{}, {"a": 1}, {"a": {"b": "x"}}])
def test_a_step_that_is_not_a_table_gives_an_empty_one(data: dict) -> None:
    assert get_table(data, "a", "b") == {}
