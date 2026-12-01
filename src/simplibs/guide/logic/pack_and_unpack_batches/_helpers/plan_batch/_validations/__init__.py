from .raise_batch_empty_error import raise_batch_empty_error
from .raise_batch_root_not_allowed_error import raise_batch_root_not_allowed_error


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                            | Type     | Description                                                         |
| :----------------------------------- | :------- | :------------------------------------------------------------------ |
| `raise_batch_empty_error`            | Function | Raise the error for a text with no marker line.                     |
| `raise_batch_root_not_allowed_error` | Function | Raise the error for a path that starts outside the allowed folders. |
"""
