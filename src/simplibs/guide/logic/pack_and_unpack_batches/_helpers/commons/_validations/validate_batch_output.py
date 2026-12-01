from pathlib import Path
# Outers
from ......exceptions import GuideError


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
# validate_batch_output - the Batch Is a File

## Purpose
The check before anything is read: a folder at the path of the batch stops the run early, not after the whole folder was read.
A folder cannot be written as a file. The advice gives the two ways: name a file, or let the batch be named after the folder.
"""
