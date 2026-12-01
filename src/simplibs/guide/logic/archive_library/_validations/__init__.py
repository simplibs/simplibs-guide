from .validate_archive_folder_exists import validate_archive_folder_exists
from .validate_archive_output import validate_archive_output


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                        | Type     | Description                                              |
| :------------------------------- | :------- | :------------------------------------------------------- |
| `validate_archive_folder_exists` | Function | Check that the folder to pack exists.                    |
| `validate_archive_output`        | Function | Check that the zip to write is not the path of a folder. |
"""
