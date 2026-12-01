from simplibs.guide.logic.check_library._helpers.checks.check_no_todo_left import check_no_todo_left


def test_a_todo_is_a_finding_with_the_count_and_the_first_line() -> None:
    texts = {"README.md": "# Title\nTODO(simplibs) write the intro\nTODO(simplibs) and more\n"}

    assert check_no_todo_left(texts) == [
        {
            "id": "todo-left:README.md",
            "check": "todo-left",
            "path": "README.md",
            "message": "2 x `TODO(simplibs)`, the first on line 2: 'TODO(simplibs) write the intro'",
        }
    ]


def test_the_whole_folder_is_searched_so_a_todo_in_any_file_is_found() -> None:
    texts = {
        "README.md": "TODO(simplibs)",
        "docs/guide.md": "TODO(simplibs)",
        "src/simplibs/demo/__init__.py": "# TODO(simplibs) the notes",
        "LICENSE": "clean",
    }

    assert [finding["path"] for finding in check_no_todo_left(texts)] == ["README.md", "docs/guide.md", "src/simplibs/demo/__init__.py"]


def test_a_todo_of_the_author_is_not_the_mark_of_the_template() -> None:
    assert check_no_todo_left({"a.py": "# TODO: later\n# TODO(me): later\n# todo(simplibs)\n"}) == []


def test_files_without_a_todo_give_nothing() -> None:
    assert check_no_todo_left({"a.py": "x = 1\n", "b.md": "text\n"}) == []


def test_no_texts_give_nothing() -> None:
    assert check_no_todo_left({}) == []
