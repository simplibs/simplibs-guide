from pathlib import Path
# Inners
from .raise_batch_output_is_folder_error import raise_batch_output_is_folder_error


def validate_batch_output(
    output: Path,
) -> None:
    """Check that the batch to write is not the path of a folder.

    Args:
        output: The path of the batch.

    Raises:
        GuideError: If the path is a folder that exists.
    """

    # 1. A folder cannot be written as a file
    if output.is_dir():
        raise_batch_output_is_folder_error(output)


_DESIGN_NOTES = """
# validate_batch_output - the Batch Is a File

## Purpose
The check before anything is read: a folder at the path of the batch stops the run early, not after the whole folder was read.
"""
