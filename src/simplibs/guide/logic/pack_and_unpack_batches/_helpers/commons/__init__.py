from .MARKER_PATTERN import MARKER_PATTERN
from .pack_batch import pack_batch


_DESIGN_NOTES = """
# Commons Sub-Package

## Purpose
What more than one of the folders next to it uses. Nothing here leaves the library.

## Internal Components Registry

| Component        | Type     | Description                                                                                   |
| :--------------- | :------- | :-------------------------------------------------------------------------------------------- |
| `MARKER_PATTERN` | Constant | The line that starts a file in a batch: `# >>> relative/path`, with no spaces after the path. |
| `pack_batch`     | Function | Pack the files of a folder into one batch, or only list what would be packed.                 |
| `_constants`     | Folder   | The fixed values used here; not exported.                                                     |
| `_tools`         | Folder   | The small steps used here; not exported.                                                      |
| `_validations`   | Folder   | The checks and the errors they raise; not exported.                                           |
"""
