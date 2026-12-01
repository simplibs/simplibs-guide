from simplibs.guide.logic.archive_library._helpers._constants import EXCLUDED_FILE_PATTERNS


def test_the_files_that_are_left_out_in_every_folder() -> None:
    assert EXCLUDED_FILE_PATTERNS == ("*.pyc", "*.pyo", "*.pyd", "*.zip", "*.whl", ".coverage", ".coverage.*", ".DS_Store", "Thumbs.db", ".env")
