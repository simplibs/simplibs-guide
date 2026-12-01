from simplibs.guide.logic.archive_library._helpers._constants import EXCLUDED_FOLDERS


def test_the_folders_that_are_left_out_by_name() -> None:
    assert EXCLUDED_FOLDERS == frozenset(
        {".git", ".venv", "venv", "_old", "__pycache__", ".idea", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules"}
    )


def test_the_folders_are_a_frozenset() -> None:
    assert isinstance(EXCLUDED_FOLDERS, frozenset)


def test_the_backup_folder_is_left_out_by_its_exact_name() -> None:
    assert "_old" in EXCLUDED_FOLDERS
    assert not {"_old2", "old", "_Old"} & EXCLUDED_FOLDERS


def test_the_folders_of_the_root_are_not_among_them() -> None:
    assert not {"__DOC__", "dist", "build"} & EXCLUDED_FOLDERS
