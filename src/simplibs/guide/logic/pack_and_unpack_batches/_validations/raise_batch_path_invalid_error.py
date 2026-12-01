from typing import NoReturn
# Outers
from ....exceptions import GuideError


def raise_batch_path_invalid_error(
    path: str,
    reason: str,
) -> NoReturn:
    """Raise the error for a path of the batch that cannot be used.

    Args:
        path: The path as it was written in the batch.
        reason: One short clause: what is wrong with it.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; nothing of the batch has been written yet
    raise GuideError(
        error_name="GUIDE_BATCH_PATH_INVALID_ERROR",
        what=f"A path of the batch cannot be used: {reason}.",
        value=path,
        expected="a path relative to the folder, without a drive, a root or `..`, that names a file",
        how_to_fix=(
            "Correct the line `# >>> path` in the batch; no file has been written.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_path_invalid_error - One Card for Every Wrong Path

## Purpose
The text of the path (a drive, `..`, nothing) and the disk (a link that leads out, a folder in the place of a file) have different causes and the same way out, so the reason is a clause of the sentence.
"""
