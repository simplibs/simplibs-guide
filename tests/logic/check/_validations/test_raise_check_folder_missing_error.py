from collections.abc import Callable
from pathlib import Path

from simplibs.guide.logic.check._validations import raise_check_folder_missing_error


def test_the_card_of_the_error(assert_card: Callable[..., None], tmp_path: Path) -> None:
    folder = tmp_path / "simplibs-demo"

    assert_card(
        lambda: raise_check_folder_missing_error(folder),
        error_name="GUIDE_CHECK_FOLDER_MISSING_ERROR",
        what="The folder to check does not exist or is not a folder.",
        value=str(folder),
        expected="the folder of a library, `simplibs-<name>`",
        how_to_fix=(
            "Give the path of the folder of the library: `simplibs-guide check <folder>`.",
            "Or run the command inside that folder, without an argument.",
        ),
    )


def test_the_path_is_shown_as_a_text(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_check_folder_missing_error(Path("nowhere")),
        error_name="GUIDE_CHECK_FOLDER_MISSING_ERROR",
        what="The folder to check does not exist or is not a folder.",
        value="nowhere",
        expected="the folder of a library, `simplibs-<name>`",
        how_to_fix=(
            "Give the path of the folder of the library: `simplibs-guide check <folder>`.",
            "Or run the command inside that folder, without an argument.",
        ),
    )
