from .EXCLUDED_FILE_PATTERNS import EXCLUDED_FILE_PATTERNS
from .EXCLUDED_FOLDER_PATTERNS import EXCLUDED_FOLDER_PATTERNS
from .EXCLUDED_FOLDERS import EXCLUDED_FOLDERS
from .EXCLUDED_ROOT_FILE_PATTERNS import EXCLUDED_ROOT_FILE_PATTERNS
from .EXCLUDED_ROOT_FILES import EXCLUDED_ROOT_FILES
from .EXCLUDED_ROOT_FOLDERS import EXCLUDED_ROOT_FOLDERS


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component                     | Type     | Description                                                                                                                                                              |
| :---------------------------- | :------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `EXCLUDED_FILE_PATTERNS`      | Constant | The files a zip leaves out, in every folder, by a pattern of their name.                                                                                                 |
| `EXCLUDED_FOLDER_PATTERNS`    | Constant | The folders a zip leaves out by a pattern of their name.                                                                                                                 |
| `EXCLUDED_FOLDERS`            | Constant | The folders a zip leaves out at any depth: those of `.gitignore`, and `.git`, because a zip handed over must not carry the history.                                      |
| `EXCLUDED_ROOT_FILE_PATTERNS` | Constant | The patterns of the files a zip leaves out only in the root of the packed folder: the batches the tools make, like `/*_batch.txt` in `.gitignore`.                       |
| `EXCLUDED_ROOT_FILES`         | Constant | The files a zip leaves out only in the root of the packed folder, by their whole name, like `/_create_files.py` and the others in `.gitignore`.                          |
| `EXCLUDED_ROOT_FOLDERS`       | Constant | The folders a zip leaves out only in the root of the packed folder, like `/dist/`, `/build/` and `/__DOC__/` in `.gitignore`: a library may have a package of that name. |
"""
