from typing import NoReturn
# Outers
from ......exceptions import GuideError


def raise_batch_unreadable_error(
    path: str,
    reason: str,
) -> NoReturn:
    """Raise the error for a batch file that exists but cannot be read.

    Args:
        path: The batch file.
        reason: What went wrong, as the system or the decoder said it.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; nothing of the batch has been written yet
    raise GuideError(
        error_name="GUIDE_BATCH_UNREADABLE_ERROR",
        what=f"The batch file could not be read: {reason}.",
        value=path,
        expected="a text file in UTF-8 that can be read",
        how_to_fix=(
            "Check the rights of the file.",
            "Save the batch again as UTF-8.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_unreadable_error - the File Cannot Be Read

## Purpose
The rights, or a file that is not UTF-8 (a batch saved by an editor in another encoding), end here and not in a traceback.
"""
