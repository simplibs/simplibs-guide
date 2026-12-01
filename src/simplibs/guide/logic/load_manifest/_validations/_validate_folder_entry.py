# Inners
from ._raise_manifest_entry_error import _raise_manifest_entry_error
from ._validate_relative_path import _validate_relative_path


def _validate_folder_entry(
    entry: object,
) -> None:
    """Check one `[[folder]]` entry.

    Args:
        entry: The entry as it stands in the TOML.

    Raises:
        GuideError: If the entry is not a table or its `target` is not a relative path.
    """

    # 1. An entry is a table
    if not isinstance(entry, dict):
        _raise_manifest_entry_error(repr(entry), "a `[[folder]]` entry is not a table", "a table with `target`")

    # 2. Its target
    _validate_relative_path(str(entry.get("target", "?")), "target", entry.get("target"))


_DESIGN_NOTES = """
# _validate_folder_entry — a Folder Has Only a Target

## Purpose
The entry of a folder the generator makes by itself: there is no source and no kind, only the place.
"""
