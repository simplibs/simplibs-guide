import re
from typing import Final


TODO_PATTERN: Final[re.Pattern[str]] = re.compile(r"TODO\(simplibs\)")
"""A `TODO(simplibs)`: something the template left for the author."""
