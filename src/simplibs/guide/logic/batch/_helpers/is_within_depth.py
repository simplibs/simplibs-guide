from pathlib import Path


def is_within_depth(
    path: Path,
    max_depth: int | None,
) -> bool:
    """Tell whether a file lies at most `max_depth` folders deep.

    Args:
        path: The path of the file, relative to the packed folder.
        max_depth: How many folders deep a file may lie; `0` for the files of the folder itself; `None` for any depth.

    Returns:
        `True` when the file is not deeper than allowed.
    """

    # 1. The folders above a file are all its parts but the last
    return max_depth is None or len(path.parts) - 1 <= max_depth


_DESIGN_NOTES = """
# is_within_depth - How Deep a File May Lie

## Purpose
`--max-depth 0` packs only the files of the folder itself, `1` one level of folders below it, and so on. No limit means any depth.
"""
