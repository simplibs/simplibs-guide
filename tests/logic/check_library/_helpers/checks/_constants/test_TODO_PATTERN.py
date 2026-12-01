import pytest

from simplibs.guide.logic.check_library._helpers.checks._constants import TODO_PATTERN


@pytest.mark.parametrize(
    ("text", "count"),
    [
        pytest.param("TODO(simplibs)", 1, id="alone"),
        pytest.param("# TODO(simplibs) write the rest", 1, id="in-a-line"),
        pytest.param("TODO(simplibs) and TODO(simplibs)", 2, id="twice"),
        pytest.param("a\nTODO(simplibs)\nb\nTODO(simplibs)", 2, id="on-two-lines"),
        pytest.param("xTODO(simplibs)x", 1, id="inside-a-word"),
    ],
)
def test_the_mark_of_the_template_is_found(text: str, count: int) -> None:
    assert len(TODO_PATTERN.findall(text)) == count


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("", id="empty"),
        pytest.param("TODO", id="a-todo-of-the-author"),
        pytest.param("TODO(me)", id="another-name-in-brackets"),
        pytest.param("todo(simplibs)", id="lowercase"),
        pytest.param("TODO (simplibs)", id="a-space-before-the-bracket"),
        pytest.param("TODO(Simplibs)", id="a-capital-s"),
        pytest.param("TODO(simplibs", id="not-closed"),
    ],
)
def test_a_todo_of_another_kind_is_left_alone(text: str) -> None:
    assert TODO_PATTERN.findall(text) == []
