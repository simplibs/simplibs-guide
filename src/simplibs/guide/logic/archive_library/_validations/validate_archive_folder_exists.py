from pathlib import Path
# Outers
from ....exceptions import GuideError


def validate_archive_folder_exists(
    folder: Path,
) -> None:
    """Check that the folder to pack exists.

    Args:
        folder: The folder to pack.

    Raises:
        GuideError: If the path does not exist or is not a folder.
    """

    # 1. A path that is not a folder cannot be packed
    if not folder.is_dir():
        raise GuideError(
            error_name="GUIDE_ARCHIVE_FOLDER_MISSING_ERROR",
            what="The folder to pack does not exist or is not a folder.",
            value=str(folder),
            expected="the path of an existing folder",
            how_to_fix=(
                "Give the path of the folder to pack: `simplibs-guide zip <folder>`.",
                "Or run the command inside that folder, without an argument.",
            ),
        )


_DESIGN_NOTES = """
# validate_archive_folder_exists - the Folder Must Be There

## Purpose
Runs before anything is read or written, so a wrong path is noticed at once and nothing is left half done.
Raised before anything is read or written, so the message is about the path and nothing is left half done.
"""
