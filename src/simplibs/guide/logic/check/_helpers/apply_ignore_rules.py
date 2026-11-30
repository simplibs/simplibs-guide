# Inners
from .DEFAULT_IGNORED_CHECKS import DEFAULT_IGNORED_CHECKS
from .IgnoreRule import IgnoreRule
from .matches_glob import matches_glob


def apply_ignore_rules(
    texts: dict[str, str],
    rules: list[IgnoreRule],
    check: str,
) -> dict[str, str]:
    """Take the files that the rules leave out of one check from the texts.

    Args:
        texts: The path and the text of every text file of the folder.
        rules: The rules of the author.
        check: The name of the check that is going to search the texts, such as `todo-left`.

    Returns:
        The texts without the files that a rule of this check matches, in the order they were given.
    """

    # 1. Only the rules that name this check count; a rule without `checks` names the four searches for something left
    patterns = [rule["path"] for rule in rules if check in rule.get("checks", DEFAULT_IGNORED_CHECKS)]

    # 2. A file stays when no pattern matches it
    return {path: text for path, text in texts.items() if not any(matches_glob(path, pattern) for pattern in patterns)}


_DESIGN_NOTES = """
# apply_ignore_rules — the Files a Check May Not Look At

## Purpose
Gives each check the texts that the author has not left out of it. The rules differ by check: a folder of guides is left out of the search for a token,
but its links are still worth checking, so the answer depends on the name of the check.

## Not Here
A rule that matches no file is reported by `find_unused_ignore_rules`, which looks at all the texts and not at those of one check.
"""
