from typing import Final


EXCLUDED_FILE_PATTERNS: Final[tuple[str, ...]] = ("*.pyc", "*.pyo", "*.pyd", "*.zip", "*.whl", ".coverage", ".coverage.*", ".DS_Store", "Thumbs.db", ".env")
"""The files a zip leaves out, in every folder, by a pattern of their name."""


_DESIGN_NOTES = """
# EXCLUDED_FILE_PATTERNS - What a Zip Leaves Out by a Pattern of a File

## Purpose
The list of the script `_create_code_zip.py`, written out again. A test keeps the two equal.
"""
