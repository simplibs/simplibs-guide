from typing import NoReturn
# Outers
from ......exceptions import GuideError


def raise_batch_root_not_allowed_error(
    path: str,
    allowed: tuple[str, ...],
) -> NoReturn:
    """Raise the error for a path that starts outside the allowed folders.

    Args:
        path: The path as it was written in the batch.
        allowed: The first folders that were allowed.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; nothing of the batch has been written yet
    raise GuideError(
        error_name="GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR",
        what="A path of the batch does not start in an allowed folder.",
        value=path,
        expected=f"a path that starts with one of {allowed}",
        how_to_fix=(
            "Correct the path in the batch; no file has been written.",
            "Or leave `allowed_roots` (the option `--only` of the command) out to allow any first folder.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_root_not_allowed_error - the List of First Folders

## Purpose
The list protects a batch from writing outside the places the author named, for example into the root of the repository.
"""
