import fnmatch

# Inners
from .WORKING_ROOT_FILE_PATTERNS import WORKING_ROOT_FILE_PATTERNS
from .WORKING_ROOT_FILES import WORKING_ROOT_FILES


def is_working_file(
    target: str,
) -> bool:
    """Tell whether a path is a working file, which is not part of the repository.

    Args:
        target: The path relative to the library folder, written with `/`.

    Returns:
        `True` for everything in `__DOC__/`, and for a file of the root that is in `WORKING_ROOT_FILES` or fits `WORKING_ROOT_FILE_PATTERNS`.
    """

    # 1. Everything in `__DOC__/`
    if target.startswith("__DOC__/"):
        return True

    # 2. A file of the root, by its whole name or by a pattern; a path with a slash lies deeper and never fits (the `*` of a pattern would cross folders)
    if "/" in target:
        return False
    return target in WORKING_ROOT_FILES or any(fnmatch.fnmatchcase(target, pattern) for pattern in WORKING_ROOT_FILE_PATTERNS)


_DESIGN_NOTES = """
# is_working_file — Not Everything in the Folder Is the Repository

## Purpose
`.gitignore` leaves out the tools that the author copies into the root (`/_create_files.py` and the others, each by its whole name),
and `__DOC__/` lies outside the repository. The checks must neither require these files nor read them.

## Whole Names, and One Pattern
The tools are named in full: a prefix such as `_create_files` would also take a file of the library that happens to start with it, and a tool of
`__DOC__/_tools/` that is not in the list is found by a test. The one pattern is for the batches the tools make (`<folder name>_batch.txt`), whose
name carries the name of the folder. A path with a slash is never a file of the root, because the `*` of a pattern would also match across folders.
"""
