from pathlib import PurePosixPath, PureWindowsPath
# Inners
from ._raise_manifest_entry_error import _raise_manifest_entry_error


def _validate_relative_path(
    entry_label: str,
    key: str,
    value: object,
) -> None:
    """Check that the `target` or the `source` of an entry is a relative path that stays inside its folder.

    Args:
        entry_label: What the error should name: the `target` of the entry.
        key: The key that is checked: `target` or `source`.
        value: The value of the key.

    Raises:
        GuideError: If the value is not a text, is empty, is absolute, has a drive, has a backslash or leaves the folder with `..`.
    """

    # 1. A text that is not empty
    if not isinstance(value, str) or not value:
        _raise_manifest_entry_error(entry_label, f"`{key}` is missing or is not a text", f"`{key}` is a path written with `/`")

    # 2. Relative, with `/`, without a drive, and inside the folder
    path = PurePosixPath(value)
    if path.is_absolute() or PureWindowsPath(value).drive or "\\" in value or ".." in path.parts:
        _raise_manifest_entry_error(entry_label, f"`{key}` is not a relative path inside its folder", f"`{key}` is a relative path written with `/`, without `..` or a drive like `C:`")


_DESIGN_NOTES = """
# _validate_relative_path — a Path That Cannot Escape

## Purpose
The targets are written into a library folder and the sources are read from the templates. A path that is absolute
or climbs out with `..` would write or read somewhere else, so it is stopped at the manifest.

## The Drive
`PurePosixPath` takes `C:/x` and `C:x` for relative paths, though on Windows they leave the folder. The drive is what
`PureWindowsPath` reads before the first slash, so a path that has one is refused too.
"""
