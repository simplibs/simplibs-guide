from simplibs.guide.logic.check_library._helpers.checks.check_no_tokens_left import check_no_tokens_left


def test_a_token_is_a_finding_with_the_count_and_the_first_line() -> None:
    texts = {"pyproject.toml": 'name = "simplibs-@@NAME@@"\nversion = "@@VERSION@@"\n'}

    assert check_no_tokens_left(texts) == [
        {
            "id": "token-left:pyproject.toml",
            "check": "token-left",
            "path": "pyproject.toml",
            "message": "2 x token(s) `@@...@@`, the first on line 1: 'name = \"simplibs-@@NAME@@\"'",
        }
    ]


def test_the_whole_folder_is_searched_so_a_token_in_any_file_is_found() -> None:
    texts = {"README.md": "@@NAME@@", "src/simplibs/demo/__init__.py": "# @@IMPORT@@", "LICENSE": "clean"}

    assert [finding["path"] for finding in check_no_tokens_left(texts)] == ["README.md", "src/simplibs/demo/__init__.py"]


def test_what_only_looks_like_a_token_is_left_alone() -> None:
    assert check_no_tokens_left({"a.md": "@@name@@ @@ @@NAME2@@ @NAME@ {NAME}"}) == []


def test_files_without_a_token_give_nothing() -> None:
    assert check_no_tokens_left({"a.py": "x = 1\n", "b.md": "text\n"}) == []


def test_no_texts_give_nothing() -> None:
    assert check_no_tokens_left({}) == []
