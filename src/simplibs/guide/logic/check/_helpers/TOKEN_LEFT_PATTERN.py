import re
from typing import Final


TOKEN_LEFT_PATTERN: Final[re.Pattern[str]] = re.compile(r"@@[A-Z]+@@")
"""A token that the generator left or the author brought back: capital letters between two `@@`."""
