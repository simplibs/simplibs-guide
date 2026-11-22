from typing import Final


EXCLUDED_FOLDERS: Final[frozenset[str]] = frozenset({".git", ".venv", "venv", "__DOC__", "__NEW__", "__pycache__", ".idea", ".pytest_cache", "htmlcov"})
"""The folders a zip leaves out at any depth: those of `.gitignore`, and `.git`, because a zip handed over must not carry the history."""


_DESIGN_NOTES = """
# EXCLUDED_FOLDERS - What a Zip Leaves Out by the Name of a Folder

## Purpose
The list of the script `_create_code_zip.py`, written out again. A test keeps the two equal; when one changes, the other changes with it.

## Not Here: `dist` and `build`
They count only in the root of the packed folder, like `/dist/` and `/build/` in `.gitignore`, so they are in `EXCLUDED_ROOT_FOLDERS`.
"""
