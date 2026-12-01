from .raise_batch_nothing_to_pack_error import raise_batch_nothing_to_pack_error
from .validate_batch_folder_exists import validate_batch_folder_exists
from .validate_batch_max_depth import validate_batch_max_depth
from .validate_batch_output import validate_batch_output


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                           | Type     | Description                                                |
| :---------------------------------- | :------- | :--------------------------------------------------------- |
| `raise_batch_nothing_to_pack_error` | Function | Raise the error for a folder with no file left to pack.    |
| `validate_batch_folder_exists`      | Function | Check that the folder to pack exists.                      |
| `validate_batch_max_depth`          | Function | Check that the depth is not below zero.                    |
| `validate_batch_output`             | Function | Check that the batch to write is not the path of a folder. |
"""
