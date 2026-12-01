from pathlib import Path
from typing import Callable

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._validations import raise_batch_nothing_to_pack_error


@pytest.mark.parametrize("skipped", [0, 1, 12])
def test_the_card_of_the_error_says_how_many_files_were_left_out(assert_card: Callable[..., None], skipped: int) -> None:
    assert_card(
        lambda: raise_batch_nothing_to_pack_error(Path("lib"), skipped),
        error_name="GUIDE_BATCH_NOTHING_TO_PACK_ERROR",
        what=f"No file is left to pack into the batch ({skipped} left out).",
        value="lib",
        expected="a folder with at least one text file that git does not leave out",
        how_to_fix=(
            "Check the folder and `--max-depth`: what git leaves out is never packed.",
            "Files that are not UTF-8 text, or that have a line starting with the marker, are left out; `--dry-run` lists them.",
        ),
    )


def test_the_value_is_the_folder_as_text(assert_card: Callable[..., None]) -> None:
    folder = Path("work") / "lib"

    assert_card(
        lambda: raise_batch_nothing_to_pack_error(folder, 0),
        error_name="GUIDE_BATCH_NOTHING_TO_PACK_ERROR",
        what="No file is left to pack into the batch (0 left out).",
        value=str(folder),
        expected="a folder with at least one text file that git does not leave out",
        how_to_fix=(
            "Check the folder and `--max-depth`: what git leaves out is never packed.",
            "Files that are not UTF-8 text, or that have a line starting with the marker, are left out; `--dry-run` lists them.",
        ),
    )
