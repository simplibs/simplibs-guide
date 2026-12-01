from typing import Final


EXCLUDED_FOLDER_PATTERNS: Final[tuple[str, ...]] = ("*.egg-info",)
"""The folders a zip leaves out by a pattern of their name."""


_DESIGN_NOTES = """
# EXCLUDED_FOLDER_PATTERNS - What a Zip Leaves Out by a Pattern of a Folder

## Purpose
The list of the script `_create_code_zip.py`, written out again. A test keeps the two equal.
"""
