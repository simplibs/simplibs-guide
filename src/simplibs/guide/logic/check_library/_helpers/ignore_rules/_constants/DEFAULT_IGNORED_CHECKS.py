from typing import Final


DEFAULT_IGNORED_CHECKS: Final[tuple[str, ...]] = ("token-left", "todo-left", "comment-left", "placeholder-left")
"""The checks that a rule leaves its files out of when it has no key `checks`: the four searches for something left."""


_DESIGN_NOTES = """
# DEFAULT_IGNORED_CHECKS — What a Rule Without `checks` Means

## Purpose
A rule that has only a `path` and a `reason` keeps its old meaning: its files are not searched for a token, a `TODO(simplibs)`, a comment or a placeholder.
The check of the links is not here, so the links of such a file are still checked until a rule names `link-broken`.
"""
