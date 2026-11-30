from pathlib import Path
from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_check_folder_missing_error(
    folder: Path,
) -> NoReturn:
    """Raise the error for a folder to check that does not exist.

    Args:
        folder: The folder that was given.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_CHECK_FOLDER_MISSING_ERROR",
        what="The folder to check does not exist or is not a folder.",
        value=str(folder),
        expected="the folder of a library, `simplibs-<name>`",
        how_to_fix=(
            "Give the path of the folder of the library: `simplibs-guide check <folder>`.",
            "Or run the command inside that folder, without an argument.",
        ),
    )


_DESIGN_NOTES = """
# raise_check_folder_missing_error — a Wrong Path

## Purpose
Raised before anything is read, so the message is about the path, not about a missing file inside it.
"""
