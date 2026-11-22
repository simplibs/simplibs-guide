from simplibs.guide.logic.archive._helpers import EXCLUDED_ROOT_FILE_PATTERNS


def test_the_files_that_are_left_out_only_in_the_root() -> None:
    assert EXCLUDED_ROOT_FILE_PATTERNS == ("_create_files*",)
