from .WORKING_ROOT_FILE_PATTERNS import WORKING_ROOT_FILE_PATTERNS
from .WORKING_ROOT_FILES import WORKING_ROOT_FILES


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component                    | Type     | Description                                                                                                                                           |
| :--------------------------- | :------- | :---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `WORKING_ROOT_FILE_PATTERNS` | Constant | The patterns of the working files of the root: the batches the tools make (`<folder name>_batch.txt`), not part of the repository.                    |
| `WORKING_ROOT_FILES`         | Constant | The tools of `__DOC__/_tools/` and the files they make, when they are copied into the root of the library: working files, not part of the repository. |
"""
