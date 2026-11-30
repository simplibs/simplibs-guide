# Outers
from ..Finding import Finding
# Inners
from .IgnoreRule import IgnoreRule
from .make_finding import make_finding
from .matches_glob import matches_glob


def find_unused_ignore_rules(
    texts: dict[str, str],
    rules: list[IgnoreRule],
) -> list[Finding]:
    """Report the rules that match no file.

    Args:
        texts: The path and the text of every text file of the folder.
        rules: The rules of the author.

    Returns:
        A finding `ignore-unused` for each rule that matches no file, in the order of the rules.
    """

    # 1. A rule that matches nothing is a leftover; it would only hide the next file of that name
    return [
        make_finding("ignore-unused", f"pyproject.toml#{rule['path']}", f"the rule {rule['path']!r} of `[tool.simplibs-guide.check]` matches no file; delete it")
        for rule in rules
        if not any(matches_glob(path, rule["path"]) for path in texts)
    ]


_DESIGN_NOTES = """
# find_unused_ignore_rules — a Deviation That Stays Honest

## Purpose
Keeps the list of rules true: a rule that matches no file is a finding, so that a rule that outlived its files does not stay in `pyproject.toml`
and hide a new file of that name.

## All the Texts
A rule is used when it matches any file of the folder, whatever check it names. So the question is asked of all the texts, not of those that one check searches.

## The Id of the Finding
The path of an `ignore-unused` finding is `pyproject.toml#<pattern>`, so that two unused rules have two different ids.
"""
