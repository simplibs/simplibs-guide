from .is_excluded_file import is_excluded_file
from .is_excluded_folder import is_excluded_folder


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
What the code next to this folder uses, sorted by who uses it. Nothing here leaves the library.

## Internal Components Registry

| Component            | Type     | Description                               |
| :------------------- | :------- | :---------------------------------------- |
| `is_excluded_file`   | Function | Say whether a zip leaves a file out.      |
| `is_excluded_folder` | Function | Say whether a zip leaves a folder out.    |
| `_constants`         | Folder   | The fixed values used here; not exported. |
"""
