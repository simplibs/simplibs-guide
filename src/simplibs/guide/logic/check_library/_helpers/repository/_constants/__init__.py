from .IGNORED_FOLDERS import IGNORED_FOLDERS
from .IGNORED_ROOT_FOLDERS import IGNORED_ROOT_FOLDERS


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component              | Type     | Description                                                                                                               |
| :--------------------- | :------- | :------------------------------------------------------------------------------------------------------------------------ |
| `IGNORED_FOLDERS`      | Constant | The folders that are not part of the repository, at any depth (a folder that ends with `.egg-info` is left out too).      |
| `IGNORED_ROOT_FOLDERS` | Constant | The folders that are not part of the repository only in the root of the library (`/dist/` and `/build/` in `.gitignore`). |
"""
