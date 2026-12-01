from .LIBRARY_PREFIX import LIBRARY_PREFIX
from .NAME_PATTERN import NAME_PATTERN


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component        | Type     | Description                                                                                                             |
| :--------------- | :------- | :---------------------------------------------------------------------------------------------------------------------- |
| `LIBRARY_PREFIX` | Constant | The start of the name of every library of the system, and so of the name of its folder.                                 |
| `NAME_PATTERN`   | Constant | The shape of `NAME`: it begins with a letter and holds lowercase letters and digits, in words joined by single hyphens. |
"""
