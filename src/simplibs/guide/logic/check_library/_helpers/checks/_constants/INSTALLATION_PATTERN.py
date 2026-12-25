import re
from typing import Final


INSTALLATION_PATTERN: Final[re.Pattern[str]] = re.compile(r"^## [^\n]*Installation[^\n]*$.*?(?=^## |\Z)", re.MULTILINE | re.DOTALL)
"""The section *Installation* of a README, from its heading to the next one of the same level."""


_DESIGN_NOTES = """
# INSTALLATION_PATTERN — One Section of the README

## Purpose
The dependencies are looked for only where they are meant to be listed.
"""
