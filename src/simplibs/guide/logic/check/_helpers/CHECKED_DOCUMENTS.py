from typing import Final


CHECKED_DOCUMENTS: Final[frozenset[str]] = frozenset({"README.md", "CHANGELOG.md"})
"""The two documents that are searched for comments and placeholders: the ones a reader meets first."""
