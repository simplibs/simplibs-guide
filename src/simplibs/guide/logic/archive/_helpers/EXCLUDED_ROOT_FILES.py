from typing import Final


EXCLUDED_ROOT_FILES: Final[frozenset[str]] = frozenset({"_create_files.py", "_create_files_test.txt", "_create_code_zip.py", "_fix_line_endings.py", "_create_batch.py", "_create_bare_batch.py"})
"""The files a zip leaves out only in the root of the packed folder, by their whole name, like `/_create_files.py` and the others in `.gitignore`."""


_DESIGN_NOTES = """
# EXCLUDED_ROOT_FILES - What a Zip Leaves Out Only in the Root, by the Name of a File

## Purpose
The tools of `__DOC__/_tools/` and the files they make, when the author copies them into the root of the library to use them: they are not part of the repository, and a zip handed over must not carry them. A name with a leading slash in `.gitignore` means the root only; the same file name deeper in the folder is a file of the library and is packed.

## Whole Names, Not Patterns
The tools are exact names. A pattern such as `_create_files*` would also leave out a file of the library that happens to start with it, and a tool without its name would be committed without a word. The one thing that cannot be a name is the batch a tool makes, because it carries the name of the folder; that is `EXCLUDED_ROOT_FILE_PATTERNS`.

## One List in Several Places
The list of the script `_create_code_zip.py`, written out again. A test keeps the two equal, and keeps both equal to `.gitignore`; when one changes, the others change with it.
"""
