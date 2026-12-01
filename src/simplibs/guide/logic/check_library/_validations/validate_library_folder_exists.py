from pathlib import Path
# Outers
from ....exceptions import GuideError


def validate_library_folder_exists(
    folder: Path,
) -> None:
    """Check that the folder to check exists.

    Args:
        folder: The folder of the library.

    Raises:
        GuideError: If the path does not exist or is not a folder.
    """

    # 1. A path that is not a folder cannot be checked
    if not folder.is_dir():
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
# validate_library_folder_exists — a Wrong Path Is Named First

## Purpose
`is_dir` is false for a path that does not exist and for a file alike, and both are the same mistake of the person
who typed the path. The error names the path before any file inside it is read.
Raised before anything is read, so the message is about the path, not about a missing file inside it.
"""
