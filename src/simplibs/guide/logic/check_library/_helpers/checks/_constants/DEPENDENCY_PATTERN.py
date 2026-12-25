import re
from typing import Final


DEPENDENCY_PATTERN: Final[re.Pattern[str]] = re.compile(r"(?!TODO)\s*([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[^\]]*\])?\s*(?:>=\s*([\d.]*\d))?")
"""A dependency of `pyproject.toml`: the first group is the name, the second the lower bound (`None` without one). The `TODO` line of the skeleton is not one."""


_DESIGN_NOTES = """
# DEPENDENCY_PATTERN — Name and Lower Bound

## Purpose
Only the name and the `>=` bound are compared, so the rest of the requirement syntax is left unread.
"""
