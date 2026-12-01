from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._validations import validate_batch_output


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


def test_the_card_of_the_error(assert_card: Callable[..., None], tmp_path: Path) -> None:
    assert_card(
        lambda: validate_batch_output(tmp_path),
        error_name="GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR",
        what="The batch cannot be written, because its path is a folder.",
        value=str(tmp_path),
        expected="the path of a file, such as `library_batch.txt`",
        how_to_fix=(
            "Give a file name: `simplibs-guide create-batch <folder> -o <file.txt>`.",
            "Or leave `-o` out: the batch is then named after the folder and put in the current folder.",
        ),
    )


def test_the_value_is_the_path_as_text(assert_card: Callable[..., None], tmp_path: Path) -> None:
    output = tmp_path / "out"
    output.mkdir()

    assert_card(
        lambda: validate_batch_output(output),
        error_name="GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR",
        what="The batch cannot be written, because its path is a folder.",
        value=str(output),
        expected="the path of a file, such as `library_batch.txt`",
        how_to_fix=(
            "Give a file name: `simplibs-guide create-batch <folder> -o <file.txt>`.",
            "Or leave `-o` out: the batch is then named after the folder and put in the current folder.",
        ),
    )
