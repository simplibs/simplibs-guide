import re
from typing import Final


LICENSE_YEAR_PATTERN: Final[re.Pattern[str]] = re.compile(r"Copyright \(c\) (\d{4})")
"""The line of the licence with the year; the group is the year."""


_DESIGN_NOTES = """
# LICENSE_YEAR_PATTERN — the Year of the License

## Purpose
The four digits after `Copyright (c) `. The line stands once in `LICENSE`, so the first match is the year.
"""
