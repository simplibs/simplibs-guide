import fnmatch
from pathlib import Path
# Inners
from .EXCLUDED_FILE_PATTERNS import EXCLUDED_FILE_PATTERNS
from .EXCLUDED_ROOT_FILE_PATTERNS import EXCLUDED_ROOT_FILE_PATTERNS
from .EXCLUDED_ROOT_FILES import EXCLUDED_ROOT_FILES


def is_excluded_file(
    relative: Path,
) -> bool:
    """Say whether a zip leaves a file out.

    Args:
        relative: The path of the file, relative to the packed folder.

    Returns:
        `True` when the name of the file fits a pattern, or is one of the names or fits one of the patterns of the root and the file lies in the root.
    """

    # 1. The root has its own names (whole names) and its own patterns, and they count only for a file in the root
    in_root = len(relative.parts) == 1
    if in_root and relative.name in EXCLUDED_ROOT_FILES:
        return True

    # 2. The patterns of every folder, and those of the root when the file lies in the root
    patterns = EXCLUDED_FILE_PATTERNS + (EXCLUDED_ROOT_FILE_PATTERNS if in_root else ())
    return any(fnmatch.fnmatchcase(relative.name, pattern) for pattern in patterns)


_DESIGN_NOTES = """
# is_excluded_file - a File by Its Name

## Purpose
`/_create_files.py` and the other tools in `.gitignore` begin with a slash: they mean the root only. The same file name deeper in the
folder is a file of the library and is packed. The names of the root are whole names, so a file that only starts like one of them is packed; the one pattern of the root, `*_batch.txt`, is for the output of the tools that make a batch, whose name carries the name of the folder.
"""
