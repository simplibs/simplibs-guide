import re
from typing import Final


NAME_PATTERN: Final[re.Pattern[str]] = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")
"""The shape of `NAME`: it begins with a letter and holds lowercase letters and digits, in words joined by single hyphens."""


_DESIGN_NOTES = """
# NAME_PATTERN — the Shape of a Name

## Purpose
A name begins with a letter and holds lowercase letters and digits in words joined by single hyphens, as chapter 2
of the structure guide says.

## `fullmatch`
The pattern is used with `fullmatch`, never `match`: with `$` a name that ends with a newline would pass.
"""
