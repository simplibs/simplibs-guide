from simplibs.guide.logic.check._helpers import IGNORED_FOLDERS, IGNORED_ROOT_FOLDERS


def test_the_folders_that_are_ignored_at_any_depth() -> None:
    assert IGNORED_FOLDERS == {
        ".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules",
    }


def test_the_folders_cannot_be_changed() -> None:
    assert type(IGNORED_FOLDERS) is frozenset


def test_a_folder_that_may_be_a_package_is_not_ignored_at_every_depth() -> None:
    assert IGNORED_FOLDERS & IGNORED_ROOT_FOLDERS == frozenset()
