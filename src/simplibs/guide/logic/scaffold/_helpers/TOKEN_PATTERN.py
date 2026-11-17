import re
from typing import Final


TOKEN_PATTERN: Final[re.Pattern[str]] = re.compile(r"@@([A-Z]+)@@")
"""A token: capital letters between two `@@`; the group is its name. A bare `@@` in a text is not a token."""
