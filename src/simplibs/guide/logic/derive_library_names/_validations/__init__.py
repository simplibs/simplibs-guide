from .validate_library_folder_name import validate_library_folder_name


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                      | Type     | Description                                                                           |
| :----------------------------- | :------- | :------------------------------------------------------------------------------------ |
| `_raise_invalid_name_error`    | Function | Raise the error for a name that breaks the rules of the name. Not exported.           |
| `_raise_keyword_name_error`    | Function | Raise the error for a name whose import name is a Python keyword. Not exported.       |
| `_raise_missing_prefix_error`  | Function | Raise the error for a folder name that does not start with `simplibs-`. Not exported. |
| `validate_library_folder_name` | Function | Check the name of a library folder against the rules of the name.                     |
"""
