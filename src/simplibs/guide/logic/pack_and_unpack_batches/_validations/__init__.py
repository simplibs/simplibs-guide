from .raise_batch_duplicate_path_error import raise_batch_duplicate_path_error
from .raise_batch_path_invalid_error import raise_batch_path_invalid_error
from .raise_batch_write_failed_error import raise_batch_write_failed_error
from .validate_batch_destination import validate_batch_destination


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                          | Type     | Description                                                                         |
| :--------------------------------- | :------- | :---------------------------------------------------------------------------------- |
| `raise_batch_duplicate_path_error` | Function | Raise the error for a path that is listed twice.                                    |
| `raise_batch_path_invalid_error`   | Function | Raise the error for a path of the batch that cannot be used.                        |
| `raise_batch_write_failed_error`   | Function | Raise the error for a folder or a file that the disk did not let the command write. |
| `validate_batch_destination`       | Function | Check that a file of the batch can be written where its path says.                  |
"""
