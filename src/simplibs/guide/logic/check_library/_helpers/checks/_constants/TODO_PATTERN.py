import re
from typing import Final


TODO_PATTERN: Final[re.Pattern[str]] = re.compile(r"TODO\(simplibs\)")
"""A `TODO(simplibs)`: something the template left for the author."""


_DESIGN_NOTES = """
# TODO_PATTERN — One Word for Unfinished

## Purpose
`TODO(simplibs)` is written the same in every template, so one search finds all of them. The word in brackets keeps
the author's own `TODO` of another kind out of the findings.
"""
