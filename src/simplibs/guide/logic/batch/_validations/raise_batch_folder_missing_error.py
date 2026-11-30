from pathlib import Path
from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_batch_folder_missing_error(
    folder: Path,
) -> NoReturn:
    """Raise the error for a folder to pack that does not exist.

    Args:
        folder: The folder that was given.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_BATCH_FOLDER_MISSING_ERROR",
        what="The folder to pack does not exist or is not a folder.",
        value=str(folder),
        expected="the path of an existing folder",
        how_to_fix=(
            "Give the path of the folder to pack: `simplibs-guide create-batch <folder>`.",
            "Or run the command inside that folder, without an argument.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_folder_missing_error - the Folder to Pack Is Not There

## Purpose
A path that is not a folder cannot be packed. The advice gives the two ways: name the folder, or stand in it.
"""
