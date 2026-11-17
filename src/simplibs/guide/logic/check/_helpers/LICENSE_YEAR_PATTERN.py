import re
from typing import Final


LICENSE_YEAR_PATTERN: Final[re.Pattern[str]] = re.compile(r"Copyright \(c\) (\d{4})")
"""The line of the licence with the year; the group is the year."""
