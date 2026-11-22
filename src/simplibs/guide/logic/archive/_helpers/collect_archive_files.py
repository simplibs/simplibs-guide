import os
from pathlib import Path
# Inners
from .is_excluded_file import is_excluded_file
from .is_excluded_folder import is_excluded_folder


def collect_archive_files(
    folder: Path,
) -> list[Path]:
    """Collect the files to pack.

    Args:
        folder: The folder to pack.

    Returns:
        The files, relative to the folder, in a fixed order: folders and files are sorted by name at every level.
    """

    # 1. Walk the folder; the left-out folders are dropped from the walk, so they are never entered (a few only in the root, which is the folder itself)
    files: list[Path] = []
    for current, subfolders, names in os.walk(folder):
        subfolders[:] = sorted(name for name in subfolders if not is_excluded_folder(name, Path(current) == folder))

        # 2. The files of this folder, in order, without those that are left out
        for name in sorted(names):
            relative = (Path(current) / name).relative_to(folder)
            if not is_excluded_file(relative):
                files.append(relative)

    return files


_DESIGN_NOTES = """
# collect_archive_files - the Same List Every Time

## Purpose
The order is fixed, so two zips of the same folder hold the same paths in the same order, and a preview shows
exactly what the writing will do.
"""
