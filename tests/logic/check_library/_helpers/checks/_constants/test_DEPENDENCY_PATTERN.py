from simplibs.guide.logic.check_library._helpers.checks._constants import DEPENDENCY_PATTERN


def test_the_name_and_the_bound_are_read() -> None:
    assert DEPENDENCY_PATTERN.match("simplibs-x[testing] >= 1.2.0").groups() == ("simplibs-x", "1.2.0")


def test_the_todo_line_of_the_skeleton_is_not_a_dependency() -> None:
    assert DEPENDENCY_PATTERN.match("TODO(simplibs): one line") is None
