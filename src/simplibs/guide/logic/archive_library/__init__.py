from .types import ArchiveReport
from .archive_folder import archive_folder
from .collect_archive_files import collect_archive_files


_DESIGN_NOTES = """
# Archive Sub-Package

## Purpose
Packs a folder into a zip, without what git leaves out: the same work as the script `__DOC__/_tools/_create_code_zip.py`, so that it can also be
asked for on the command line, `simplibs-guide zip <folder>`. It reads the folder and writes the one zip; it changes nothing else.

## Internal Components Registry

| Component               | Type     | Description                                                                                        |
| :---------------------- | :------- | :------------------------------------------------------------------------------------------------- |
| `ArchiveReport`         | Type     | What was done: the folder, the zip, the packed paths, whether it was written.                      |
| `archive_folder`        | Function | Collects the files of a folder and writes them into a zip, or only lists them.                     |
| `collect_archive_files` | Function | The files a folder holds, without what is left out, in a fixed order; `batch` packs files with it. |
| `_helpers`              | Folder   | What the files here use, sorted by who uses it; not exported.                                      |
| `_validations`          | Folder   | The checks and the errors they raise; not exported.                                                |
| `types`                 | Folder   | The types that leave the domain.                                                                   |

## Layering & Design
- The lists of what is left out are the lists of the script template `scripts/create_code_zip.py.tmpl`, written out again here, because the
  script is one file with no import and this folder is code of the library. A test keeps the two equal; when one list changes, the other changes with it.
- The walk is exported as `collect_archive_files`: `batch` packs files with it (`create_batch`), so that the lists of what is left out stay in one place.
"""
