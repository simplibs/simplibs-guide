import re
from typing import Final


TOKEN_LEFT_PATTERN: Final[re.Pattern[str]] = re.compile(r"@@[A-Z]+@@")
"""A token that the generator left or the author brought back: capital letters between two `@@`."""


_DESIGN_NOTES = """
# TOKEN_LEFT_PATTERN — a Token That Was Not Filled

## Purpose
Finds `@@NAME@@` in a finished file. It has the shape of `TOKEN_PATTERN` of the scaffold, but is a copy: a domain
never imports the `_helpers` of another one, and this pattern only finds, while the other one is part of filling.
"""
