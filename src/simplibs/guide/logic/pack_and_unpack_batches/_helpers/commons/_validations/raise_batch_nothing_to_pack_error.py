from pathlib import Path
from typing import NoReturn
# Outers
from ......exceptions import GuideError


def raise_batch_nothing_to_pack_error(
    folder: Path,
    skipped: int,
) -> NoReturn:
    """Raise the error for a folder with no file left to pack.

    Args:
        folder: The folder that was packed.
        skipped: How many files were left out because they are not text or have a marker line.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; the count says whether the folder is empty or everything was left out
    raise GuideError(
        error_name="GUIDE_BATCH_NOTHING_TO_PACK_ERROR",
        what=f"No file is left to pack into the batch ({skipped} left out).",
        value=str(folder),
        expected="a folder with at least one text file that git does not leave out",
        how_to_fix=(
            "Check the folder and `--max-depth`: what git leaves out is never packed.",
            "Files that are not UTF-8 text, or that have a line starting with the marker, are left out; `--dry-run` lists them.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_nothing_to_pack_error - an Empty Batch Is Not Written

## Purpose
A batch with no file would be a file that `create_files` refuses (no marker line). The count of the files that were left out tells whether the folder is empty or whether everything in
it was text the batch cannot hold. A preview never raises this; it lists what was left out.
"""
