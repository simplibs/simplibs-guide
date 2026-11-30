from pathlib import Path
from typing import Callable

from simplibs.guide.logic.batch._validations import raise_batch_output_is_folder_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_output_is_folder_error(Path("target")),
        error_name="GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR",
        what="The batch cannot be written, because its path is a folder.",
        value="target",
        expected="the path of a file, such as `library_batch.txt`",
        how_to_fix=(
            "Give a file name: `simplibs-guide create-batch <folder> -o <file.txt>`.",
            "Or leave `-o` out: the batch is then named after the folder and put in the current folder.",
        ),
    )


def test_the_value_is_the_path_as_text(assert_card: Callable[..., None]) -> None:
    output = Path("work") / "out"

    assert_card(
        lambda: raise_batch_output_is_folder_error(output),
        error_name="GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR",
        what="The batch cannot be written, because its path is a folder.",
        value=str(output),
        expected="the path of a file, such as `library_batch.txt`",
        how_to_fix=(
            "Give a file name: `simplibs-guide create-batch <folder> -o <file.txt>`.",
            "Or leave `-o` out: the batch is then named after the folder and put in the current folder.",
        ),
    )
