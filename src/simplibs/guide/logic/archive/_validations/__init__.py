from .raise_archive_folder_missing_error import raise_archive_folder_missing_error
from .raise_archive_output_is_folder_error import raise_archive_output_is_folder_error
from .validate_archive_folder_exists import validate_archive_folder_exists
from .validate_archive_output import validate_archive_output


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks of the folder to pack and of the zip to write, and the errors they raise. Nothing here leaves the library.

## Internal Components Registry

| Component                              | Type     | Description                                            |
| :------------------------------------- | :------- | :----------------------------------------------------- |
| `validate_archive_folder_exists`       | Function | The folder to pack exists and is a folder.             |
| `validate_archive_output`              | Function | The zip to write is not the path of a folder.          |
| `raise_archive_folder_missing_error`   | Function | The folder to pack does not exist.                     |
| `raise_archive_output_is_folder_error` | Function | The zip to write is the path of a folder.              |
"""
