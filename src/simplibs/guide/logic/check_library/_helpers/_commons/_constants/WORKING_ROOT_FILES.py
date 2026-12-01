from typing import Final


WORKING_ROOT_FILES: Final[frozenset[str]] = frozenset({"_create_files.py", "_create_files_test.txt", "_create_code_zip.py", "_fix_line_endings.py", "_create_batch.py", "_create_bare_batch.py"})
"""The tools of `__DOC__/_tools/` and the files they make, when they are copied into the root of the library: working files, not part of the repository."""


_DESIGN_NOTES = """
# WORKING_ROOT_FILES - the Tools Copied into the Root

## Purpose
The author copies a tool of `__DOC__/_tools/` into the root to use it, and may forget to clean up. The checks must neither require these files nor read them, and `.gitignore` leaves them out (`/_create_files.py` and the others).

## Whole Names, Not a Prefix
Exact names, like `.gitignore`. A file of the library that only starts like one of them is a file of the library. The batch a tool makes carries the name of the folder, so it is not here; that is `WORKING_ROOT_FILE_PATTERNS`.

## One List in Several Places
The same names stand in `.gitignore.tmpl`, in the archive and in the script `_create_code_zip.py`. A test keeps them equal.
"""
