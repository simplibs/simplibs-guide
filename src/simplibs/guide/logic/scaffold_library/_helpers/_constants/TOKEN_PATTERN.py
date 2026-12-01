import re
from typing import Final


TOKEN_PATTERN: Final[re.Pattern[str]] = re.compile(r"@@([A-Z]+)@@")
"""A token: capital letters between two `@@`; the group is its name. A bare `@@` in a text is not a token."""


_DESIGN_NOTES = """
# TOKEN_PATTERN — What Is a Token

## Purpose
`@@`, capital letters and `@@`. No digits and no underscore, so a token is a plain word (`NAME`, `IMPORT`, …) and a
stray `@@` in a text is not taken for one. A token that is not on the list of the manifest is an error, never left in
the file.
"""
