from typing import Final


IGNORABLE_CHECKS: Final[tuple[str, ...]] = ("token-left", "todo-left", "comment-left", "placeholder-left", "link-broken")
"""The checks whose files a rule of the author can leave out: the ones that a text of the folder is the cause of."""


_DESIGN_NOTES = """
# IGNORABLE_CHECKS — What a Rule May Name

## Purpose
The names that the key `checks` of a rule may hold. A check of the skeleton (`missing-file`, `file-differs`) or of a fact (`version-differs`) is not on the
list: its finding is not about the text of a file that the author may keep, and a rule that named it would only hide a real mistake.

## Where It Is Used
`read_ignore_rules` hands it to `validate_ignore_rules`, so that the validation does not import from the helpers (that would be a cycle).
"""
