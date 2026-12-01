from .raise_manifest_missing_error import raise_manifest_missing_error
from .raise_manifest_unreadable_error import raise_manifest_unreadable_error


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                         | Type     | Description                                                      |
| :-------------------------------- | :------- | :--------------------------------------------------------------- |
| `raise_manifest_missing_error`    | Function | Raise the error for a manifest file that does not exist.         |
| `raise_manifest_unreadable_error` | Function | Raise the error for a manifest file that cannot be read as TOML. |
"""
