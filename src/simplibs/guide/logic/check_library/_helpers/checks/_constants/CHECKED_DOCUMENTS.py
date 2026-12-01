from typing import Final


CHECKED_DOCUMENTS: Final[frozenset[str]] = frozenset({"README.md", "CHANGELOG.md"})
"""The two documents that are searched for comments and placeholders: the ones a reader meets first."""


_DESIGN_NOTES = """
# CHECKED_DOCUMENTS — the Two Pages a Reader Sees First

## Purpose
A comment or a placeholder is looked for only in the README and the CHANGELOG. In a source file, a guide or a template
they are meant (the templates are full of them), so searching there would only make noise.
"""
