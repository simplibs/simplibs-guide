from .raise_about_missing_error import raise_about_missing_error
from .raise_target_conflict_error import raise_target_conflict_error
from .raise_unknown_token_error import raise_unknown_token_error
from .raise_write_failed_error import raise_write_failed_error
from .validate_no_target_conflicts import validate_no_target_conflicts


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks of the plan against the disk and the errors they raise. Nothing here leaves the library.

## Internal Components Registry

| Component                      | Type     | Description                                                          |
| :----------------------------- | :------- | :------------------------------------------------------------------- |
| `validate_no_target_conflicts` | Function | A file where a folder belongs, or a folder where a file belongs.     |
| `raise_target_conflict_error`  | Function | A path of the plan clashes with something on the disk.               |
| `raise_unknown_token_error`    | Function | A template uses a token that is not on the list.                     |
| `raise_about_missing_error`    | Function | The template of the about text does not exist.                       |
| `raise_write_failed_error`     | Function | The disk refused to write a folder or a file of the library.         |
"""
