# Outers
from ......exceptions import GuideError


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
# validate_batch_max_depth - the Depth Is Zero or More

## Purpose
`None` means any depth; a number below zero is a mistake that would silently pack nothing, so it is an error.
No file lies above the folder itself, so a depth below zero would pack nothing. The command line passes the number on as it is; this is the one place that refuses it.
"""
