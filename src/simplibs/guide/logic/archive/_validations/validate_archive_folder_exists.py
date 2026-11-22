from pathlib import Path
# Inners
from .raise_archive_folder_missing_error import raise_archive_folder_missing_error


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
        raise_archive_folder_missing_error(folder)


_DESIGN_NOTES = """
# validate_archive_folder_exists - the Folder Must Be There

## Purpose
Runs before anything is read or written, so a wrong path is noticed at once and nothing is left half done.
"""
