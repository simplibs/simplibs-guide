from typing import Final


WORKING_ROOT_FILE_PATTERNS: Final[tuple[str, ...]] = ("*_batch.txt",)
"""The patterns of the working files of the root: the batches the tools make (`<folder name>_batch.txt`), not part of the repository."""


_DESIGN_NOTES = """
# WORKING_ROOT_FILE_PATTERNS - the Batches the Tools Make

## Purpose
The tools `create-batch` and `create-bare-batch` write a batch named after the folder into the current folder; when the author stands in the root of a library, the file lies there. The checks must neither require it nor read it, and `.gitignore` leaves it out (`/*_batch.txt`).

## The Root Only
`is_working_file` applies the patterns only to a file of the root, because the `*` of a pattern would also match across folders.

## One List in Several Places
The same pattern stands in `.gitignore.tmpl`, in the archive and in the script `_create_code_zip.py`. A test keeps them equal.
"""
