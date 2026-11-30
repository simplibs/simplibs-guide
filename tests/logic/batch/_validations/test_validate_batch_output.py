from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.batch._validations import validate_batch_output


def test_a_path_that_does_not_exist_yet_is_accepted(tmp_path: Path) -> None:
    assert validate_batch_output(tmp_path / "out.txt") is None


def test_a_file_that_exists_is_accepted_because_it_is_written_again(tmp_path: Path) -> None:
    file = tmp_path / "out.txt"
    file.write_text("x", encoding="utf-8")

    assert validate_batch_output(file) is None


def test_a_folder_is_refused_and_named(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as info:
        validate_batch_output(tmp_path)

    assert info.value.error_name == "GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR"
    assert info.value.value == str(tmp_path)
