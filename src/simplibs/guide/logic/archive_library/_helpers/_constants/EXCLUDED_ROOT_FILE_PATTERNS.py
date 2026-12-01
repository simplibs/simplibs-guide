from typing import Final


EXCLUDED_ROOT_FILE_PATTERNS: Final[tuple[str, ...]] = ("*_batch.txt",)
"""The patterns of the files a zip leaves out only in the root of the packed folder: the batches the tools make, like `/*_batch.txt` in `.gitignore`."""


_DESIGN_NOTES = """
# EXCLUDED_ROOT_FILE_PATTERNS - the Batches the Tools Make, in the Root Only

## Purpose
The tools `create-batch` and `create-bare-batch` write `<folder name>_batch.txt` and `<folder name>_bare_batch.txt` into the current folder, and when the author stands in the root of a library, the file lies there. It holds the whole code of the library, so it must neither be committed nor travel in a zip handed over. The name carries the name of the folder, so it cannot be a whole name in `EXCLUDED_ROOT_FILES`; one pattern covers both outputs, and also `_create_files_batch.txt`.

## The Root Only
Like `/*_batch.txt` in `.gitignore`: the pattern counts only for a file in the root of the packed folder. A file of the same kind deeper in the folder is a file of the library.

## One List in Several Places
The same pattern stands in `.gitignore.tmpl`, in the check and in the script `_create_code_zip.py`. A test keeps them equal.
"""
