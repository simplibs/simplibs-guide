import re
from typing import Final


COMMENT_PATTERN: Final[re.Pattern[str]] = re.compile(r"<!--")
"""The start of an HTML comment."""


_DESIGN_NOTES = """
# COMMENT_PATTERN — the Start of a Comment

## Purpose
Only the start `<!--` is searched, not the whole comment: a comment can run over many lines, and one start is enough
to say that the guidance of the template was left in the file.
"""
