from typing import Final


EXCLUDED_ROOT_FOLDERS: Final[frozenset[str]] = frozenset({"dist", "build"})
"""The folders a zip leaves out only in the root of the packed folder, like `/dist/` and `/build/` in `.gitignore`: a library may have a package of that name."""


_DESIGN_NOTES = """
# EXCLUDED_ROOT_FOLDERS - What a Zip Leaves Out Only in the Root, by the Name of a Folder

## Purpose
A name with a leading slash in `.gitignore` means the root only. `/dist/` and `/build/` are the output of the build of the library; a folder of the same name deeper in the tree (for example a package `src/simplibs/<n>/build/`) is a part of the library and is packed.

## One List in Two Places
The list of the script `_create_code_zip.py`, written out again. A test keeps the two equal; when one changes, the other changes with it.
"""
