from .types import BatchBuildReport, BatchReport
from .create_bare_batch import create_bare_batch
from .create_batch import create_batch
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

The reverse is `create_batch`: the text files of a folder packed into one batch, the command `simplibs-guide create-batch`.

The lossy variant for an AI is `create_bare_batch`: only the `.py` files, without comments, docstrings and design notes, the command `simplibs-guide create-bare-batch`.

## Internal Components Registry

| Component           | Type     | Description                                                                              |
| :------------------ | :------- | :--------------------------------------------------------------------------------------- |
| `BatchBuildReport`  | Type     | What the packing did: the files, the files left out with the reason, whether it wrote.   |
| `BatchReport`       | Type     | What the writing did: the files, which of them were overwritten, whether it wrote.       |
| `create_bare_batch` | Function | The Python code of a folder in one batch, without comments, docstrings and design notes. |
| `create_batch`      | Function | The text files of a folder packed into one batch: the reverse of `create_files`.         |
| `create_files`      | Function | The batch file read and the two steps in one call, for a folder.                         |
| `plan_batch`        | Function | Cuts the text of a batch into the files and checks every path; writes nothing.           |
| `write_batch`       | Function | Writes the plan into a folder, or only reports what would happen.                        |
| `_helpers`          | Folder   | What the files here use, sorted by who uses it; not exported.                            |
| `_validations`      | Folder   | The checks and the errors they raise; not exported.                                      |
| `types`             | Folder   | The types that leave the domain.                                                         |

## Layering & Design
- Everything is planned and checked before the first file is written, so a wrong path never leaves half of a batch.
- `create_batch` and `create_bare_batch` use the walk of `archive` (its public `collect_archive_files`, through `pack_batch`), so that the lists of what is left out stay in one place.
- The paths follow the script of the library: the same marker, the same rule for an empty content (an empty file), the same single newline at the end of a file. A test keeps the two together.
- A command may write over a file that exists, as the script does: a batch is a set of files the author has just agreed on. `--dry-run` shows which ones would be overwritten.
"""
