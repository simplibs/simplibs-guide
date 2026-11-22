from .BatchReport import BatchReport
from .create_files import create_files
from .plan_batch import plan_batch
from .write_batch import write_batch


_DESIGN_NOTES = """
# Batch Sub-Package

## Purpose
Makes files from a batch: one text that holds many files, each one started by a line `# >>> relative/path`. It is the
command `simplibs-guide create-files`, and the same work as the script `_create_files.py` that a library carries: first
a plan of every file (nothing is written while any path is wrong), then the writing. The two steps are exported
separately, as in `scaffold`, so that a caller can look at the plan between them.

## Internal Components Registry

| Component      | Type     | Description                                                                         |
| :------------- | :------- | :---------------------------------------------------------------------------------- |
| `BatchReport`  | Type     | What the writing did: the files, which of them were overwritten, whether it wrote.  |
| `plan_batch`   | Function | Cuts the text of a batch into the files and checks every path; writes nothing.      |
| `write_batch`  | Function | Writes the plan into a folder, or only reports what would happen.                   |
| `create_files` | Function | The batch file read and the two steps in one call, for a folder.                    |
| `_helpers`     | Folder   | Cutting the text, reading the file, cleaning one path, encoding one content; not exported. |
| `_validations` | Folder   | The check of a destination on the disk and the errors; not exported.                |

## Layering & Design
- Everything is planned and checked before the first file is written, so a wrong path never leaves half of a batch.
- The paths follow the script of the library: the same marker, the same rule for an empty content (an empty file), the same single newline at the end of a file. A test keeps the two together.
- A command may write over a file that exists, as the script does: a batch is a set of files the author has just agreed on. `--dry-run` shows which ones would be overwritten.
"""
