from .raise_write_failed_error import raise_write_failed_error
from .validate_no_target_conflicts import validate_no_target_conflicts


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                      | Type     | Description                                                                                   |
| :----------------------------- | :------- | :-------------------------------------------------------------------------------------------- |
| `_raise_target_conflict_error` | Function | Raise the error for a path of the plan that clashes with something on the disk. Not exported. |
| `raise_write_failed_error`     | Function | Raise the error for a folder or a file that the disk did not let the library write.           |
| `validate_no_target_conflicts` | Function | Check that no path of the plan clashes with something of another kind on the disk.            |
"""
