from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.archive_library._validations import validate_archive_output


def test_a_path_that_does_not_exist_yet_is_accepted(tmp_path: Path) -> None:
    assert validate_archive_output(tmp_path / "out.zip") is None


def test_a_file_that_exists_is_accepted_because_it_is_written_again(tmp_path: Path) -> None:
    file = tmp_path / "out.zip"
    file.write_text("x", encoding="utf-8")

    assert validate_archive_output(file) is None


def test_a_folder_is_refused(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as info:
        validate_archive_output(tmp_path)

    assert info.value.error_name == "GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR"


def test_the_error_names_the_path_and_the_way_out(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as info:
        validate_archive_output(tmp_path)

    error = info.value
    assert error.error_name == "GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR"
    assert error.what == "The zip cannot be written, because its path is a folder."
    assert error.value == str(tmp_path)
    assert error.expected == "the path of a file, such as `library.zip`"
    assert error.how_to_fix == (
        "Give a file name that ends with `.zip`: `simplibs-guide zip <folder> -o <file.zip>`.",
        "Or leave `-o` out: the zip is then named after the folder and put in the current folder.",
    )
