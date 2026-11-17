from typing import Final


TEMPLATE_KINDS: Final[frozenset[str]] = frozenset({"copy", "tokens", "fill", "empty"})
"""The kinds of an entry: `copy` (byte for byte), `tokens` (tokens filled in), `fill` (tokens filled in, `TODO(simplibs)` left), `empty` (an empty file, no source)."""
