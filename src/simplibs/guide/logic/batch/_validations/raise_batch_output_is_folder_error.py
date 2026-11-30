from pathlib import Path
from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_batch_output_is_folder_error(
    output: Path,
) -> NoReturn:
    """Raise the error for a batch to write whose path is a folder.

    Args:
        output: The path that was given for the batch.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR",
        what="The batch cannot be written, because its path is a folder.",
        value=str(output),
        expected="the path of a file, such as `library_batch.txt`",
        how_to_fix=(
            "Give a file name: `simplibs-guide create-batch <folder> -o <file.txt>`.",
            "Or leave `-o` out: the batch is then named after the folder and put in the current folder.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_output_is_folder_error - the Batch Cannot Be a Folder

## Purpose
A folder cannot be written as a file. The advice gives the two ways: name a file, or let the batch be named after the folder.
"""
