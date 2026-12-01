from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_batch_duplicate_path_error(
    path: str,
) -> NoReturn:
    """Raise the error for a path that is listed twice.

    Args:
        path: The path that is listed twice, as it was cleaned.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; nothing of the batch has been written yet
    raise GuideError(
        error_name="GUIDE_BATCH_DUPLICATE_PATH_ERROR",
        what="One path is listed twice in the batch.",
        value=path,
        expected="every path once",
        how_to_fix=(
            "Keep one block for the path: the later block would overwrite the earlier one.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_duplicate_path_error - Two Blocks, One File

## Purpose
The second block would silently replace the first; the author most likely pasted the same block twice or forgot to change a path.
"""
