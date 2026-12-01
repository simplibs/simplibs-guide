from simplibs.guide.logic.archive_library._helpers._constants import EXCLUDED_ROOT_FILES


def test_the_files_that_are_left_out_only_in_the_root() -> None:
    assert EXCLUDED_ROOT_FILES == frozenset(
        {"_create_files.py", "_create_files_test.txt", "_create_code_zip.py", "_fix_line_endings.py", "_create_batch.py", "_create_bare_batch.py"}
    )


def test_the_names_are_a_frozenset() -> None:
    assert isinstance(EXCLUDED_ROOT_FILES, frozenset)


def test_every_name_is_a_whole_file_name_and_no_pattern() -> None:
    # A slash would put the file below the root, and a wildcard would make a pattern, which has its own list.
    assert all("/" not in name and "\\" not in name for name in EXCLUDED_ROOT_FILES)
    assert not any(character in name for name in EXCLUDED_ROOT_FILES for character in "*?[")
