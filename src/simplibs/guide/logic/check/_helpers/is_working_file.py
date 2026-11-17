def is_working_file(
    target: str,
) -> bool:
    """Tell whether a path is a working file, which is not part of the repository.

    Args:
        target: The path relative to the library folder, written with `/`.

    Returns:
        `True` for the files `_create_files*` in the root and everything in `__DOC__/`.
    """

    # 1. The two kinds of working files that the structure guide names
    return target.startswith("_create_files") or target.startswith("__DOC__/")


_DESIGN_NOTES = """
# is_working_file — Not Everything in the Folder Is the Repository

## Purpose
`.gitignore` leaves out `/_create_files*`, and `__DOC__/` lies outside the repository. The checks must neither
require these files nor read them.
"""
