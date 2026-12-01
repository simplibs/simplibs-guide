from typing import Any

import pytest

from simplibs.guide.logic.check_library._helpers.checks._tools import get_project_table


def test_the_table_project_is_returned() -> None:
    data = {"project": {"name": "simplibs-demo", "version": "0.1.0"}, "tool": {"x": 1}}

    assert get_project_table(data) == {"name": "simplibs-demo", "version": "0.1.0"}


def test_the_content_of_the_table_is_what_the_file_holds() -> None:
    data = {"project": {"classifiers": ["a", "b"], "urls": {"Homepage": "x"}}}

    assert get_project_table(data) == {"classifiers": ["a", "b"], "urls": {"Homepage": "x"}}


@pytest.mark.parametrize(
    "data",
    [
        pytest.param({}, id="no-data"),
        pytest.param({"tool": {"x": 1}}, id="no-table-project"),
        pytest.param({"project": {}}, id="an-empty-table"),
        pytest.param({"project": "simplibs-demo"}, id="a-text"),
        pytest.param({"project": 5}, id="an-int"),
        pytest.param({"project": True}, id="a-bool"),
        pytest.param({"project": None}, id="none"),
        pytest.param({"project": ["a"]}, id="a-list"),
        pytest.param({"project": [{"name": "x"}]}, id="an-array-of-tables"),
    ],
)
def test_a_missing_table_or_something_that_is_not_a_table_gives_an_empty_one(data: dict[str, Any]) -> None:
    assert get_project_table(data) == {}


def test_the_data_are_not_changed() -> None:
    data: dict[str, Any] = {"project": "x"}

    get_project_table(data)

    assert data == {"project": "x"}
