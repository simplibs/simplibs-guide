from pathlib import Path
# Outers
from ....exceptions import GuideError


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
# validate_archive_output - the Zip Is a File

## Purpose
A path that does not exist yet, or a file that exists and is written again, is fine; only a folder is not.
Without this check the writing would end with a bare error of the system, which does not say what to change.
"""
