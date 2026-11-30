from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_batch_max_depth_invalid_error(
    max_depth: int,
) -> NoReturn:
    """Raise the error for a depth that is below zero.

    Args:
        max_depth: The depth that was given.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR",
        what="The depth cannot be below zero.",
        value=str(max_depth),
        expected="a whole number from 0 up, where 0 means the files of the folder itself",
        how_to_fix=(
            "Give `--max-depth 0` for the files of the folder itself, `1` for one level of folders below it, and so on.",
            "Or leave `--max-depth` out: the whole folder is packed.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_max_depth_invalid_error - a Negative Depth

## Purpose
No file lies above the folder itself, so a depth below zero would pack nothing. The command line passes the number on as it is; this is the one place that refuses it.
"""
