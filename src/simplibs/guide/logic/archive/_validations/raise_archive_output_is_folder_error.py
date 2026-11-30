from pathlib import Path
from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_archive_output_is_folder_error(
    output: Path,
) -> NoReturn:
    """Raise the error for a zip to write whose path is a folder.

    Args:
        output: The path that was given for the zip.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR",
        what="The zip cannot be written, because its path is a folder.",
        value=str(output),
        expected="the path of a file, such as `library.zip`",
        how_to_fix=(
            "Give a file name that ends with `.zip`: `simplibs-guide zip <folder> -o <file.zip>`.",
            "Or leave `-o` out: the zip is then named after the folder and put in the current folder.",
        ),
    )


_DESIGN_NOTES = """
# raise_archive_output_is_folder_error - the Zip Needs a File Name

## Purpose
Without this check the writing would end with a bare error of the system, which does not say what to change.
"""
