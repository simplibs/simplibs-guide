from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_write_failed_error(
    path: str,
    reason: str,
) -> NoReturn:
    """Raise the error for a folder or a file that the disk did not let the library write.

    Args:
        path: The path that could not be written.
        reason: What the system said, for example `Permission denied`.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; what was written before stays, and the next run skips it
    raise GuideError(
        error_name="GUIDE_SCAFFOLD_WRITE_FAILED_ERROR",
        what=f"The disk did not let the library be written: {reason}.",
        value=path,
        expected="a folder that can be written, with free space",
        how_to_fix=(
            "Check the rights of the folder and the free space on the disk.",
            "What was written before the error stays; run the command again, the files that exist are skipped.",
        ),
    )


_DESIGN_NOTES = """
# raise_write_failed_error — the Disk Said No

## Purpose
`write_scaffold` is the only place that touches the disk. An `OSError` from it (rights, a full disk, a path in the
place of a folder) would reach the person as a traceback, so it is turned into the same card as every other error.
"""
