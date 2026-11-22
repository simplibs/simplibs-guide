from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.archive._validations import validate_archive_folder_exists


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
