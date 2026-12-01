from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.archive_library._validations import validate_archive_folder_exists


def test_a_folder_that_exists_is_accepted(tmp_path: Path) -> None:
    assert validate_archive_folder_exists(tmp_path) is None


def test_a_path_that_does_not_exist_is_refused(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as info:
        validate_archive_folder_exists(tmp_path / "nope")

    assert info.value.error_name == "GUIDE_ARCHIVE_FOLDER_MISSING_ERROR"


def test_a_file_is_refused(tmp_path: Path) -> None:
    file = tmp_path / "a.txt"
    file.write_text("x", encoding="utf-8")

    with pytest.raises(GuideError) as info:
        validate_archive_folder_exists(file)

    assert info.value.error_name == "GUIDE_ARCHIVE_FOLDER_MISSING_ERROR"


def test_the_error_names_the_folder_and_the_way_out() -> None:
    with pytest.raises(GuideError) as info:
        validate_archive_folder_exists(Path("missing"))

    error = info.value
    assert error.error_name == "GUIDE_ARCHIVE_FOLDER_MISSING_ERROR"
    assert error.what == "The folder to pack does not exist or is not a folder."
    assert error.value == "missing"
    assert error.expected == "the path of an existing folder"
    assert error.how_to_fix == (
        "Give the path of the folder to pack: `simplibs-guide zip <folder>`.",
        "Or run the command inside that folder, without an argument.",
    )
