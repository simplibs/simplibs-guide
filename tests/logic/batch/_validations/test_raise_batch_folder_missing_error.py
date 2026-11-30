from pathlib import Path
from typing import Callable

from simplibs.guide.logic.batch._validations import raise_batch_folder_missing_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_folder_missing_error(Path("missing")),
        error_name="GUIDE_BATCH_FOLDER_MISSING_ERROR",
        what="The folder to pack does not exist or is not a folder.",
        value="missing",
        expected="the path of an existing folder",
        how_to_fix=(
            "Give the path of the folder to pack: `simplibs-guide create-batch <folder>`.",
            "Or run the command inside that folder, without an argument.",
        ),
    )


def test_the_value_is_the_path_as_text(assert_card: Callable[..., None]) -> None:
    folder = Path("work") / "lib"

    assert_card(
        lambda: raise_batch_folder_missing_error(folder),
        error_name="GUIDE_BATCH_FOLDER_MISSING_ERROR",
        what="The folder to pack does not exist or is not a folder.",
        value=str(folder),
        expected="the path of an existing folder",
        how_to_fix=(
            "Give the path of the folder to pack: `simplibs-guide create-batch <folder>`.",
            "Or run the command inside that folder, without an argument.",
        ),
    )
