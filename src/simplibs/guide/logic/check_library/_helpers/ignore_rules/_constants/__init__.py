from .DEFAULT_IGNORED_CHECKS import DEFAULT_IGNORED_CHECKS
from .IGNORABLE_CHECKS import IGNORABLE_CHECKS


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component                | Type     | Description                                                                                                       |
| :----------------------- | :------- | :---------------------------------------------------------------------------------------------------------------- |
| `DEFAULT_IGNORED_CHECKS` | Constant | The checks that a rule leaves its files out of when it has no key `checks`: the four searches for something left. |
| `IGNORABLE_CHECKS`       | Constant | The checks whose files a rule of the author can leave out: the ones that a text of the folder is the cause of.    |
"""
