from typing import Final


EXCLUDED_FOLDERS: Final[frozenset[str]] = frozenset({".git", ".venv", "venv", "_old", "__pycache__", ".idea", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules"})
"""The folders a zip leaves out at any depth: those of `.gitignore`, and `.git`, because a zip handed over must not carry the history."""


_DESIGN_NOTES = """
# EXCLUDED_FOLDERS - What a Zip Leaves Out by the Name of a Folder

## Purpose
The list of the script `_create_code_zip.py`, written out again. A test keeps the two equal; when one changes, the other changes with it.

## Not Here: `dist`, `build` and `__DOC__`
They count only in the root of the packed folder, like `/dist/`, `/build/` and `/__DOC__/` in `.gitignore`, so they are in `EXCLUDED_ROOT_FOLDERS`.

## The Backup Folder `_old`
A copy of a folder that the author keeps while working; the older copies lie inside it, so the exact name is enough. A prefix such as `_old*` could leave a real folder out of the zip without a word, while a forgotten `_old2` outside `_old` is found by the checks, loudly.
"""
