import fnmatch
# Inners
from .EXCLUDED_FOLDER_PATTERNS import EXCLUDED_FOLDER_PATTERNS
from .EXCLUDED_FOLDERS import EXCLUDED_FOLDERS
from .EXCLUDED_ROOT_FOLDERS import EXCLUDED_ROOT_FOLDERS


def is_excluded_folder(
    name: str,
    in_root: bool,
) -> bool:
    """Say whether a zip leaves a folder out.

    Args:
        name: The name of the folder, not its path.
        in_root: Whether the folder lies directly in the packed folder; the names of the root count only there.

    Returns:
        `True` when the name is in the list of names, or in the list of the root names and the folder lies in the root, or fits a pattern of folders.
    """

    # 1. By name in every folder, by name in the root only, then by pattern; the case of the pattern counts on every system
    return (
        name in EXCLUDED_FOLDERS
        or (in_root and name in EXCLUDED_ROOT_FOLDERS)
        or any(fnmatch.fnmatchcase(name, pattern) for pattern in EXCLUDED_FOLDER_PATTERNS)
    )


_DESIGN_NOTES = """
# is_excluded_folder - a Folder by Its Name

## Purpose
The walk asks it for each folder before it goes in, so a left-out folder is never read.

## Why `in_root` Has No Default
Whether a folder lies in the root changes the answer for `dist` and `build`. A default would let a caller forget to say it, and the zip would drop a package of the library, or keep a build folder, without a word.
"""
