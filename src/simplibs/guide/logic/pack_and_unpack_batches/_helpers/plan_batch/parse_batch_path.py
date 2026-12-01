from collections.abc import Collection
from pathlib import PureWindowsPath
# Outers
from ..._validations import raise_batch_path_invalid_error
# Inners
from ._validations import raise_batch_root_not_allowed_error


def parse_batch_path(
    text: str,
    allowed_roots: Collection[str],
) -> str:
    """Turn the text after a marker into a clean relative path.

    Args:
        text: The path as it was written after the marker.
        allowed_roots: The first folders a path may start with; empty means any.

    Returns:
        The path written with `/`, without `.` parts and without the spaces around it.

    Raises:
        GuideError: If the path has a drive, a root or `..`, names no file, or starts outside the allowed folders.
    """

    # 1. Both kinds of separator count on every system, so the same batch means the same thing on all of them
    path = PureWindowsPath(text.strip())

    # 2. Nothing may leave the folder: a drive, a root (`/x`, `C:/x`, `C:x`) or `..` anywhere
    if path.anchor or ".." in path.parts:
        raise_batch_path_invalid_error(text, "it leaves the folder (a drive, a root or `..`)")

    # 3. A path must name a file; an empty one or a single `.` names nothing
    if not path.parts:
        raise_batch_path_invalid_error(text, "it names no file")

    # 4. The first folder may be limited to a list
    if allowed_roots and path.parts[0] not in allowed_roots:
        raise_batch_root_not_allowed_error(text, tuple(allowed_roots))

    return "/".join(path.parts)


_DESIGN_NOTES = """
# parse_batch_path - One Path, Cleaned and Checked

## Purpose
The rules of the script for a path (no anchor, no `..`, an optional list of first folders), made the same on every
system and extended by the one case the script does not handle: a path that names nothing.

## Why `PureWindowsPath`
The script uses `Path`, which on Linux does not see `C:/x` as a drive and does not split on a backslash. A batch is
copied between machines, so the strict reading is used everywhere: a path that would leave the folder on Windows is
refused on Linux too, and a backslash is a separator everywhere.
"""
