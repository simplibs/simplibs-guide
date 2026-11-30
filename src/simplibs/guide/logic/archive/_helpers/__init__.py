from .EXCLUDED_FILE_PATTERNS import EXCLUDED_FILE_PATTERNS
from .EXCLUDED_FOLDER_PATTERNS import EXCLUDED_FOLDER_PATTERNS
from .EXCLUDED_FOLDERS import EXCLUDED_FOLDERS
from .EXCLUDED_ROOT_FILE_PATTERNS import EXCLUDED_ROOT_FILE_PATTERNS
from .EXCLUDED_ROOT_FILES import EXCLUDED_ROOT_FILES
from .EXCLUDED_ROOT_FOLDERS import EXCLUDED_ROOT_FOLDERS
from .collect_archive_files import collect_archive_files
from .is_excluded_file import is_excluded_file
from .is_excluded_folder import is_excluded_folder


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
What a zip leaves out and the walk through the folder. Nothing here leaves the library.

## Internal Components Registry

| Component                      | Type     | Description                                                                |
| :----------------------------- | :------- | :------------------------------------------------------------------------- |
| `EXCLUDED_FOLDERS`             | Constant | The folders that are never packed, at any depth, by name.                                |
| `EXCLUDED_FOLDER_PATTERNS`     | Constant | The folders that are never packed, by pattern (`*.egg-info`).              |
| `EXCLUDED_FILE_PATTERNS`       | Constant | The files that are never packed, by pattern, in every folder.              |
| `EXCLUDED_ROOT_FILE_PATTERNS`  | Constant | The files that are left out only in the root of the packed folder, by pattern (the batches the tools make). |
| `EXCLUDED_ROOT_FILES`          | Constant | The files that are left out only in the root of the packed folder, by their whole name. |
| `EXCLUDED_ROOT_FOLDERS`        | Constant | The folders that are left out only in the root of the packed folder.       |
| `is_excluded_folder`           | Function | Whether a folder is left out.                                              |
| `is_excluded_file`             | Function | Whether a file is left out.                                                |
| `collect_archive_files`        | Function | The files to pack, relative to the folder, in a fixed order.               |
"""
