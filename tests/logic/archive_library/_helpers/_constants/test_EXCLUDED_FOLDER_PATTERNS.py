from simplibs.guide.logic.archive_library._helpers._constants import EXCLUDED_FOLDER_PATTERNS


def test_the_folders_that_are_left_out_by_a_pattern() -> None:
    assert EXCLUDED_FOLDER_PATTERNS == ("*.egg-info",)
