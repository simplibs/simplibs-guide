from pathlib import Path
# Inners
from .iter_repository_files import iter_repository_files


def read_repository_texts(
    root: Path,
) -> dict[str, str]:
    """Read the text files of a library folder.

    Args:
        root: The folder of the library.

    Returns:
        The path (relative, written with `/`) and the text of each file; the folders that are not the repository, the working files and the files that are not UTF-8 text are left out.
    """

    # 1. Every file of the repository, in a fixed order
    texts: dict[str, str] = {}
    for relative in iter_repository_files(root):

        # 2. A file that is not text (an image, a compiled file) has nothing to search
        try:
            texts[relative] = (root / relative).read_bytes().decode("utf-8")
        except (UnicodeDecodeError, OSError):
            continue

    return texts


_DESIGN_NOTES = """
# read_repository_texts — What the Searches Look At

## Purpose
The folder is read once, in a fixed order, so the findings come in the same order in every run. Which files there are, and which folders are never entered,
is decided by `iter_repository_files`; this function only reads them and keeps what is UTF-8 text.
"""
