from .LIBRARY_PREFIX import LIBRARY_PREFIX
from .NAME_PATTERN import NAME_PATTERN


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
The two constants of the rules of the name. Nothing here leaves the library.

## Internal Components Registry

| Component        | Type     | Description                                                      |
| :--------------- | :------- | :--------------------------------------------------------------- |
| `LIBRARY_PREFIX` | Constant | The start of the name of every library of the system.            |
| `NAME_PATTERN`   | Constant | The shape of `NAME`: words of lowercase letters and digits, joined by single hyphens. |
"""
