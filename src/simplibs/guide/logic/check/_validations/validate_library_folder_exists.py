from pathlib import Path
# Inners
from .raise_check_folder_missing_error import raise_check_folder_missing_error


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
        raise_check_folder_missing_error(folder)


_DESIGN_NOTES = """
# validate_library_folder_exists — a Wrong Path Is Named First

## Purpose
`is_dir` is false for a path that does not exist and for a file alike, and both are the same mistake of the person
who typed the path. The error names the path before any file inside it is read.
"""
