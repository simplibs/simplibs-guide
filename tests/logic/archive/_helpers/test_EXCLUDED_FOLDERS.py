from simplibs.guide.logic.archive._helpers import EXCLUDED_FOLDERS


def test_the_folders_that_are_left_out_by_name() -> None:
    assert EXCLUDED_FOLDERS == frozenset(
        {".git", ".venv", "venv", "__DOC__", "__NEW__", "__pycache__", ".idea", ".pytest_cache", "htmlcov"}
    )


def test_the_folders_are_a_frozenset() -> None:
    assert isinstance(EXCLUDED_FOLDERS, frozenset)
