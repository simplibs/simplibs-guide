from pathlib import Path
# Inners
from .raise_archive_output_is_folder_error import raise_archive_output_is_folder_error


def validate_archive_output(
    output: Path,
) -> None:
    """Check that the zip to write is not the path of a folder.

    Args:
        output: The path of the zip.

    Raises:
        GuideError: If the path is a folder that exists.
    """

    # 1. A folder cannot be written as a file
    if output.is_dir():
        raise_archive_output_is_folder_error(output)


_DESIGN_NOTES = """
# validate_archive_output - the Zip Is a File

## Purpose
A path that does not exist yet, or a file that exists and is written again, is fine; only a folder is not.
"""
