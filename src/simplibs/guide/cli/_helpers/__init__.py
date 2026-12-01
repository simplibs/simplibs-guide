from .build_parser import build_parser
from .silence_closed_stdout import silence_closed_stdout


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
What the code next to this folder uses, sorted by who uses it. Nothing here leaves the library.

## Internal Components Registry

| Component               | Type     | Description                                                                                                 |
| :---------------------- | :------- | :---------------------------------------------------------------------------------------------------------- |
| `build_parser`          | Function | Build the parser of the arguments of `simplibs-guide`.                                                      |
| `silence_closed_stdout` | Function | Point the standard output at the null device, after the reader of the pipe it was writing to has closed it. |
| `_runners`              | Folder   | The commands, one file each.                                                                                |
"""
