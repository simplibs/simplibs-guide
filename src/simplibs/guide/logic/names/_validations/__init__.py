from .validate_library_folder_name import validate_library_folder_name


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks of the name of a library and the errors they raise. Nothing here leaves the library.

## Internal Components Registry

| Component                       | Type     | Description                                                      |
| :------------------------------ | :------- | :--------------------------------------------------------------- |
| `validate_library_folder_name`  | Function | Checks the prefix, the shape and the keyword; raises on the first failure. |
| `raise_missing_prefix_error`    | Function | The folder does not start with `simplibs-`.                      |
| `raise_invalid_name_error`      | Function | The name breaks the rules of the name.                           |
| `raise_keyword_name_error`      | Function | `IMPORT` would be a Python keyword.                              |
"""
