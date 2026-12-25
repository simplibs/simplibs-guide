from typing import Final


IGNORABLE_CHECKS: Final[tuple[str, ...]] = ("token-left", "todo-left", "comment-left", "placeholder-left", "link-broken", "typing-differs", "coverage-differs", "keyword-missing", "legend-missing", "dependency-differs")
"""The checks whose files a rule of the author can leave out: the searches in texts, and the facts where an author may have a reason to differ."""


_DESIGN_NOTES = """
# IGNORABLE_CHECKS — What a Rule May Name

## Purpose
The names that the key `checks` of a rule may hold. A check of the skeleton (`missing-file`, `file-differs`) or of a fact (`version-differs`) is not on the
list: its finding is not about the text of a file that the author may keep, and a rule that named it would only hide a real mistake.
The checks of typing, coverage, keyword, legend and dependencies are on it, because a library may differ there on purpose
(it is not typed, its floor is lower for a stated reason); the rule names the file and the reason.

## Where It Is Used
`read_ignore_rules` hands it to `validate_ignore_rules`, so that the validation does not import from the helpers (that would be a cycle).
"""
