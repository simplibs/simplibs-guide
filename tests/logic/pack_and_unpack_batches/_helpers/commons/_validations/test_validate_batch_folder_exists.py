from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._validations import validate_batch_folder_exists


def test_a_folder_that_exists_is_accepted(tmp_path: Path) -> None:
    assert validate_batch_folder_exists(tmp_path) is None


def test_a_path_that_does_not_exist_is_refused_and_named(tmp_path: Path) -> None:
    folder = tmp_path / "nowhere"

    with pytest.raises(GuideError) as info:
        validate_batch_folder_exists(folder)

    assert info.value.error_name == "GUIDE_BATCH_FOLDER_MISSING_ERROR"
    assert info.value.value == str(folder)


def test_a_file_is_not_a_folder_and_is_refused(tmp_path: Path) -> None:
    file = tmp_path / "a.txt"
    file.write_text("x", encoding="utf-8")

    with pytest.raises(GuideError) as info:
        validate_batch_folder_exists(file)

    assert info.value.error_name == "GUIDE_BATCH_FOLDER_MISSING_ERROR"
    assert info.value.value == str(file)


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: validate_batch_folder_exists(Path("missing")),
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
        lambda: validate_batch_folder_exists(folder),
        error_name="GUIDE_BATCH_FOLDER_MISSING_ERROR",
        what="The folder to pack does not exist or is not a folder.",
        value=str(folder),
        expected="the path of an existing folder",
        how_to_fix=(
            "Give the path of the folder to pack: `simplibs-guide create-batch <folder>`.",
            "Or run the command inside that folder, without an argument.",
        ),
    )
