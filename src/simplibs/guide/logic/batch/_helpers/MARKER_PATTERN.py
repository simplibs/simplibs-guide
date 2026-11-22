import re
from typing import Final


MARKER_PATTERN: Final[re.Pattern[str]] = re.compile(r"^# >>> (.+?)[ \t]*$", re.MULTILINE)
"""The line that starts a file in a batch: `# >>> relative/path`, with no spaces after the path."""


_DESIGN_NOTES = """
# MARKER_PATTERN - Where a File Begins

## Purpose
The pattern of the script `_create_files.py`, written out again. A test keeps the two equal, because a batch made for one must work with the other.

## Lines of a File That Look Like a Marker
A line of a file's content that begins with `# >>> ` would start a new file. The pattern cannot tell the difference; a batch never has such a line in a content.
"""
