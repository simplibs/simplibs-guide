from .ABOUT_SOURCE import ABOUT_SOURCE
from .TOKEN_PATTERN import TOKEN_PATTERN


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component       | Type     | Description                                                                                             |
| :-------------- | :------- | :------------------------------------------------------------------------------------------------------ |
| `ABOUT_SOURCE`  | Constant | The template, relative to the templates folder, whose whole content is the token `ABOUT`.               |
| `TOKEN_PATTERN` | Constant | A token: capital letters between two `@@`; the group is its name. A bare `@@` in a text is not a token. |
"""
