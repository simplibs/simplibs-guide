import re
from typing import Final


NAME_PATTERN: Final[re.Pattern[str]] = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")
"""The shape of `NAME`: it begins with a letter and holds lowercase letters and digits, in words joined by single hyphens."""
