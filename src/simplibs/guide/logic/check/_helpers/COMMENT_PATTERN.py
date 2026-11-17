import re
from typing import Final


COMMENT_PATTERN: Final[re.Pattern[str]] = re.compile(r"<!--")
"""The start of an HTML comment."""
