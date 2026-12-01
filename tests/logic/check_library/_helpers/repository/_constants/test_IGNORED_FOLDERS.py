from simplibs.guide.logic.check_library._helpers.repository._constants import IGNORED_FOLDERS, IGNORED_ROOT_FOLDERS


def test_the_folders_that_are_ignored_at_any_depth() -> None:
    assert IGNORED_FOLDERS == {
        ".git", ".venv", "venv", "_old", ".idea", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules",
    }


def test_the_folders_cannot_be_changed() -> None:
    assert type(IGNORED_FOLDERS) is frozenset


def test_the_backup_folder_is_ignored_by_its_exact_name_and_the_doc_folder_only_in_the_root() -> None:
    assert "_old" in IGNORED_FOLDERS
    assert not {"_old2", "old", "_Old"} & IGNORED_FOLDERS
    assert "__DOC__" not in IGNORED_FOLDERS
    assert "__DOC__" in IGNORED_ROOT_FOLDERS


def test_a_folder_that_may_be_a_package_is_not_ignored_at_every_depth() -> None:
    assert IGNORED_FOLDERS & IGNORED_ROOT_FOLDERS == frozenset()
