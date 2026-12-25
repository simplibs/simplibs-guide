import re
from typing import Final


RELEASE_HEADING_PATTERN: Final[re.Pattern[str]] = re.compile(r"^## \[([^\]]+)\] - (?:(\d{4})-\d{2}-\d{2})?", re.MULTILINE)
"""The heading of a release, `## [0.1.0] - 2026-01-31`: the first group is the version, the second the year (`None` while the date is not written yet)."""


_DESIGN_NOTES = """
# RELEASE_HEADING_PATTERN — a Release of the CHANGELOG

## Purpose
The heading `## [version] - date`. The date is optional (`None` until it is written), so a release that is not dated
yet is still read. The newest release stands first and the first release last: `search` gives the newest (the version), the last match the first (the year of `LICENSE`).
"""
