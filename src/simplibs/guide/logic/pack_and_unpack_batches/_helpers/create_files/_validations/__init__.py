from .raise_batch_missing_error import raise_batch_missing_error
from .raise_batch_unreadable_error import raise_batch_unreadable_error


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                      | Type     | Description                                                      |
| :----------------------------- | :------- | :--------------------------------------------------------------- |
| `raise_batch_missing_error`    | Function | Raise the error for a batch file that does not exist.            |
| `raise_batch_unreadable_error` | Function | Raise the error for a batch file that exists but cannot be read. |
"""
