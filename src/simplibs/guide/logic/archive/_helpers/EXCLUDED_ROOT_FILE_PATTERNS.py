from typing import Final


EXCLUDED_ROOT_FILE_PATTERNS: Final[tuple[str, ...]] = ("_create_files*",)
"""The files a zip leaves out only in the root of the packed folder, like `/_create_files*` in `.gitignore`."""


_DESIGN_NOTES = """
# EXCLUDED_ROOT_FILE_PATTERNS - What a Zip Leaves Out Only in the Root

## Purpose
A pattern with a leading slash in `.gitignore` means the root only; the same name deeper in the folder is a file of the library and is packed.
"""
