from .raise_batch_duplicate_path_error import raise_batch_duplicate_path_error
from .raise_batch_empty_error import raise_batch_empty_error
from .raise_batch_folder_missing_error import raise_batch_folder_missing_error
from .raise_batch_max_depth_invalid_error import raise_batch_max_depth_invalid_error
from .raise_batch_missing_error import raise_batch_missing_error
from .raise_batch_nothing_to_pack_error import raise_batch_nothing_to_pack_error
from .raise_batch_output_is_folder_error import raise_batch_output_is_folder_error
from .raise_batch_path_invalid_error import raise_batch_path_invalid_error
from .raise_batch_root_not_allowed_error import raise_batch_root_not_allowed_error
from .raise_batch_unreadable_error import raise_batch_unreadable_error
from .raise_batch_write_failed_error import raise_batch_write_failed_error
from .validate_batch_destination import validate_batch_destination
from .validate_batch_folder_exists import validate_batch_folder_exists
from .validate_batch_max_depth import validate_batch_max_depth
from .validate_batch_output import validate_batch_output


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The check of a destination against the disk and the errors of the domain. Nothing here leaves the library.

## Internal Components Registry

| Component                           | Type     | Description                                                            |
| :---------------------------------- | :------- | :--------------------------------------------------------------------- |
| `validate_batch_destination`        | Function | A destination inside the folder, not a folder, with only folders above it. |
| `raise_batch_missing_error`         | Function | The batch file does not exist.                                         |
| `raise_batch_unreadable_error`      | Function | The batch file cannot be read or is not UTF-8.                         |
| `raise_batch_empty_error`           | Function | The text of the batch has no marker line.                              |
| `raise_batch_path_invalid_error`    | Function | A path leaves the folder, names no file, or clashes with the disk.     |
| `raise_batch_root_not_allowed_error`| Function | A path starts in a folder that is not on the list.                     |
| `raise_batch_duplicate_path_error`  | Function | One path is listed twice in the batch.                                 |
| `raise_batch_write_failed_error`    | Function | The disk refused to write a folder or a file.                          |
| `validate_batch_folder_exists`      | Function | The folder to pack is a folder.                                        |
| `validate_batch_output`             | Function | The batch to write is not the path of a folder.                        |
| `validate_batch_max_depth`          | Function | The depth is not below zero.                                           |
| `raise_batch_folder_missing_error`  | Function | The folder to pack does not exist.                                     |
| `raise_batch_output_is_folder_error`| Function | The path of the batch to write is a folder.                            |
| `raise_batch_max_depth_invalid_error`| Function | The depth is below zero.                                              |
| `raise_batch_nothing_to_pack_error` | Function | No file is left to pack into the batch.                                |
"""
