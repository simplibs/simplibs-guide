from .is_working_file import is_working_file
from .make_finding import make_finding
from .read_pyproject import read_pyproject


_DESIGN_NOTES = """
# Commons Sub-Package

## Purpose
What more than one of the folders next to it uses. Nothing here leaves the library.

## Internal Components Registry

| Component         | Type     | Description                                                                 |
| :---------------- | :------- | :-------------------------------------------------------------------------- |
| `is_working_file` | Function | Tell whether a path is a working file, which is not part of the repository. |
| `make_finding`    | Function | Build a finding with its id.                                                |
| `read_pyproject`  | Function | Read the text of `pyproject.toml` as TOML.                                  |
| `_constants`      | Folder   | The fixed values used here; not exported.                                   |
"""
