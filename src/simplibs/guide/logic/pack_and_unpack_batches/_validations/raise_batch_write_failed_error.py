from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_batch_write_failed_error(
    path: str,
    reason: str,
) -> NoReturn:
    """Raise the error for a folder or a file that the disk did not let the command write.

    Args:
        path: The path that could not be written.
        reason: What the system said, for example `Permission denied`.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; what was written before stays, and the next run writes the whole batch again
    raise GuideError(
        error_name="GUIDE_BATCH_WRITE_FAILED_ERROR",
        what=f"The disk did not let the files be written: {reason}.",
        value=path,
        expected="a folder that can be written, with free space",
        how_to_fix=(
            "Check the rights of the folder and the free space on the disk.",
            "What was written before the error stays; run the command again, it writes the whole batch again.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_write_failed_error - the Disk Said No

## Purpose
`write_batch` is the only place that touches the disk. An `OSError` from it would reach the person as a traceback, so it becomes the same card as every other error.
"""
