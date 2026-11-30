# Inners
from .raise_batch_max_depth_invalid_error import raise_batch_max_depth_invalid_error


def validate_batch_max_depth(
    max_depth: int | None,
) -> None:
    """Check that the depth is not below zero.

    Args:
        max_depth: The depth that was given; `None` for no limit.

    Raises:
        GuideError: If the depth is below zero.
    """

    # 1. No limit is fine; a limit must be a number from zero up
    if max_depth is not None and max_depth < 0:
        raise_batch_max_depth_invalid_error(max_depth)


_DESIGN_NOTES = """
# validate_batch_max_depth - the Depth Is Zero or More

## Purpose
`None` means any depth; a number below zero is a mistake that would silently pack nothing, so it is an error.
"""
