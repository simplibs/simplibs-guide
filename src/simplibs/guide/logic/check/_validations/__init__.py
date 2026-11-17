from .raise_check_folder_missing_error import raise_check_folder_missing_error
from .validate_library_folder_exists import validate_library_folder_exists


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The check of the folder that is to be checked and its error. Nothing here leaves the library.

## Internal Components Registry

| Component                         | Type     | Description                                      |
| :-------------------------------- | :------- | :----------------------------------------------- |
| `validate_library_folder_exists`  | Function | The folder exists.                               |
| `raise_check_folder_missing_error`| Function | The folder to check does not exist.              |
"""
