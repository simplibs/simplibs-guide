from .raise_check_folder_missing_error import raise_check_folder_missing_error
from .raise_check_ignore_invalid_error import raise_check_ignore_invalid_error
from .validate_ignore_rules import validate_ignore_rules
from .validate_library_folder_exists import validate_library_folder_exists


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The check of the folder that is to be checked, the check of the rules of the author in `pyproject.toml`, and their errors. Nothing here leaves the library.

## Internal Components Registry

| Component                         | Type     | Description                                      |
| :-------------------------------- | :------- | :----------------------------------------------- |
| `validate_library_folder_exists`  | Function | The folder exists.                               |
| `raise_check_folder_missing_error`| Function | The folder to check does not exist.              |
| `raise_check_ignore_invalid_error`| Function | A rule of the author is not written as expected. |
| `validate_ignore_rules`          | Function | The rules are an array of tables with a `path`, a `reason` and, if needed, `checks`. |
"""
