import os
from pathlib import Path
# Inners
from .IGNORED_FOLDERS import IGNORED_FOLDERS
from .IGNORED_ROOT_FOLDERS import IGNORED_ROOT_FOLDERS
from .is_working_file import is_working_file


def read_repository_texts(
    root: Path,
) -> dict[str, str]:
    """Read the text files of a library folder.

    Args:
        root: The folder of the library.

    Returns:
        The path (relative, written with `/`) and the text of each file; the folders that are not the repository, the working files and the files that are not UTF-8 text are left out.
    """

    # 1. Walk the folder without the folders that are not part of the repository
    texts: dict[str, str] = {}
    for folder, subfolders, names in os.walk(root):
        at_root = Path(folder) == root
        subfolders[:] = sorted(
            name for name in subfolders
            if name not in IGNORED_FOLDERS
            and not name.endswith(".egg-info")
            and not (at_root and name in IGNORED_ROOT_FOLDERS)
        )
        for name in sorted(names):
            path = Path(folder) / name
            relative = path.relative_to(root).as_posix()
            if is_working_file(relative):
                continue

            # 2. A file that is not text (an image, a compiled file) has nothing to search
            try:
                texts[relative] = path.read_bytes().decode("utf-8")
            except (UnicodeDecodeError, OSError):
                continue

    return texts


_DESIGN_NOTES = """
# read_repository_texts — What the Searches Look At

## Purpose
The folder is read once, in a fixed order, so the findings come in the same order in every run. The folders that
the structure guide says are not part of the repository are never entered: `.git`, `.venv` and the caches at any
depth, `dist`, `build` and `__DOC__` only in the root. A library named `simplibs-build` has a package `build` that is
part of it, as `/build/` with a slash in `.gitignore` says.
"""
