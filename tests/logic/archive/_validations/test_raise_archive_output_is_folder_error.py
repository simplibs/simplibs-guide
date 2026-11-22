from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.archive._validations import raise_archive_output_is_folder_error


def test_the_error_names_the_path_and_the_way_out() -> None:
    with pytest.raises(GuideError) as info:
        raise_archive_output_is_folder_error(Path("target"))

    error = info.value
    assert error.error_name == "GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR"
    assert error.what == "The zip cannot be written, because its path is a folder."
    assert error.value == "target"
    assert error.expected == "the path of a file, such as `library.zip`"
    assert error.how_to_fix == (
        "Give a file name that ends with `.zip`: `simplibs-guide zip <folder> -o <file.zip>`.",
        "Or leave `-o` out: the zip is then named after the folder and put in the current folder.",
    )
