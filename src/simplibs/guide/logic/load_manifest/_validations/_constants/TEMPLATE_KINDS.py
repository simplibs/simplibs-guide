from typing import Final


TEMPLATE_KINDS: Final[frozenset[str]] = frozenset({"copy", "tokens", "fill", "empty"})
"""The kinds of an entry: `copy` (byte for byte), `tokens` (tokens filled in), `fill` (tokens filled in, `TODO(simplibs)` left), `empty` (an empty file, no source)."""


_DESIGN_NOTES = """
# TEMPLATE_KINDS — the Four Ways to Make a File

## Purpose
`copy`, `tokens`, `fill` and `empty` are listed once, so the validation and its error message cannot name different
sets.
"""
