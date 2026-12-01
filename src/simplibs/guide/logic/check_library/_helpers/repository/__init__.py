from .iter_repository_files import iter_repository_files
from .read_repository_texts import read_repository_texts


_DESIGN_NOTES = """
# Repository Sub-Package

## Purpose
Walks the folder of the library and reads its texts. Nothing here leaves the library.

## Internal Components Registry

| Component               | Type     | Description                                                                            |
| :---------------------- | :------- | :------------------------------------------------------------------------------------- |
| `iter_repository_files` | Function | List every file of a library folder that is part of the repository, whatever its kind. |
| `read_repository_texts` | Function | Read the text files of a library folder.                                               |
| `_constants`            | Folder   | The fixed values used here; not exported.                                              |
"""
