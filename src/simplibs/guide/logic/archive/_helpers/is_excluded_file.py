import fnmatch
from pathlib import Path
# Inners
from .EXCLUDED_FILE_PATTERNS import EXCLUDED_FILE_PATTERNS
from .EXCLUDED_ROOT_FILE_PATTERNS import EXCLUDED_ROOT_FILE_PATTERNS


def is_excluded_file(
    relative: Path,
) -> bool:
    """Say whether a zip leaves a file out.

    Args:
        relative: The path of the file, relative to the packed folder.

    Returns:
        `True` when the name of the file fits a pattern; the patterns of the root count only for a file in the root.
    """

    # 1. The patterns of every folder, and those of the root only when the file lies in the root
    patterns = EXCLUDED_FILE_PATTERNS + (EXCLUDED_ROOT_FILE_PATTERNS if len(relative.parts) == 1 else ())

    return any(fnmatch.fnmatchcase(relative.name, pattern) for pattern in patterns)


_DESIGN_NOTES = """
# is_excluded_file - a File by Its Name

## Purpose
`/_create_files*` of `.gitignore` begins with a slash: it means the root only. The same file name deeper in the
folder is a file of the library and is packed.
"""
