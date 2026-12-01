import pytest

from simplibs.guide.logic.check_library._helpers._commons import make_finding


def test_the_finding_has_the_id_and_the_three_parts() -> None:
    assert make_finding("missing-file", "README.md", "The file is missing.") == {
        "id": "missing-file:README.md",
        "check": "missing-file",
        "path": "README.md",
        "message": "The file is missing.",
    }


def test_the_keys_come_in_the_order_id_check_path_message() -> None:
    assert list(make_finding("a", "b", "c")) == ["id", "check", "path", "message"]


@pytest.mark.parametrize(
    ("check", "path", "identifier"),
    [
        pytest.param("todo-left", "docs/guide.md", "todo-left:docs/guide.md", id="a-path-with-a-slash"),
        pytest.param("file-differs", ".gitignore", "file-differs:.gitignore", id="a-dotfile"),
        pytest.param("a", "b:c", "a:b:c", id="a-colon-in-the-path"),
        pytest.param("a", "", "a:", id="an-empty-path"),
        pytest.param("a", "příliš.md", "a:příliš.md", id="letters-outside-ascii"),
    ],
)
def test_the_id_is_the_check_a_colon_and_the_path(check: str, path: str, identifier: str) -> None:
    assert make_finding(check, path, "m")["id"] == identifier


def test_the_same_problem_has_the_same_id_every_time_and_the_message_does_not_change_it() -> None:
    first = make_finding("a", "b", "first sentence")
    second = make_finding("a", "b", "another sentence")

    assert first["id"] == second["id"]


def test_every_call_gives_a_new_dict() -> None:
    first = make_finding("a", "b", "c")
    first["message"] = "changed"

    assert make_finding("a", "b", "c")["message"] == "c"


def test_the_arguments_can_be_given_as_keywords() -> None:
    assert make_finding(check="a", path="b", message="c")["id"] == "a:b"
