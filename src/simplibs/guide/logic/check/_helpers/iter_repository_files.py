import os
from pathlib import Path
# Inners
from .IGNORED_FOLDERS import IGNORED_FOLDERS
from .IGNORED_ROOT_FOLDERS import IGNORED_ROOT_FOLDERS
from .is_working_file import is_working_file


def iter_repository_files(
    root: Path,
) -> list[str]:
    """List every file of a library folder that is part of the repository, whatever its kind.

    Args:
        root: The folder of the library.

    Returns:
        The path (relative, written with `/`) of each file, in the order of the walk: the files of a folder sorted by name, then its folders sorted by name;
        the folders that are not the repository and the working files are left out.
    """

    # 1. Walk the folder without the folders that are not part of the repository
    files: list[str] = []
    for folder, subfolders, names in os.walk(root):
        at_root = Path(folder) == root
        subfolders[:] = sorted(
            name for name in subfolders
            if name not in IGNORED_FOLDERS
            and not name.endswith(".egg-info")
            and not (at_root and name in IGNORED_ROOT_FOLDERS)
        )

        # 2. A name that is no file (a link to nothing) is not listed; the working files are not part of the repository
        for name in sorted(names):
            path = Path(folder) / name
            relative = path.relative_to(root).as_posix()
            if path.is_file() and not is_working_file(relative):
                files.append(relative)

    return files


_DESIGN_NOTES = """
# iter_repository_files — Where the Walking and Its Ignored Folders Stay

## Purpose
The one place that walks the folder, so that the texts that the checks search and the files that a link may point to are the same set of paths. The check of the
links needs every file (an image, a script, a zip), and the searches need only the texts; both start from this list.

## The Order
Fixed, so the findings come in the same order in every run. The folders that the structure guide says are not part of the repository are never entered: `.git`, `.venv`
and the caches at any depth, `dist`, `build` and `__DOC__` only in the root, as `/build/` with a slash in `.gitignore` says.
"""
