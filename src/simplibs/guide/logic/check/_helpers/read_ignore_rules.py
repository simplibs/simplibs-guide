# Outers
from .._validations import validate_ignore_rules
# Inners
from .IGNORABLE_CHECKS import IGNORABLE_CHECKS
from .IgnoreRule import IgnoreRule
from .read_pyproject import read_pyproject


def read_ignore_rules(
    texts: dict[str, str],
) -> list[IgnoreRule]:
    """Read the rules of `[[tool.simplibs-guide.check.ignore]]` from `pyproject.toml`.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        The rules, in the order they are written, each with its `path` and `reason` and, when it has one, its `checks`; empty when the file, the table or the key is not there, or the file is not valid TOML (the other checks report that).

    Raises:
        GuideError: If the rules are there and are not written as an array of tables with a `path`, a `reason` and, if needed, `checks`.
    """

    # 1. A file that is missing or damaged has no rules; what is wrong with it is the business of the other checks
    data = read_pyproject(texts.get("pyproject.toml", ""))
    if data is None:
        return []

    # 2. Down to the table, one key at a time; a key that is not a table ends the search
    node: object = data
    for key in ("tool", "simplibs-guide", "check"):
        node = node.get(key) if isinstance(node, dict) else None
    if not isinstance(node, dict) or "ignore" not in node:
        return []

    # 3. Rules that are written wrong are the mistake of the person who wrote them, and the check stops on them
    rules = node["ignore"]
    validate_ignore_rules(rules, IGNORABLE_CHECKS)

    # 4. Each rule is copied, with `checks` only where the author wrote it
    read: list[IgnoreRule] = []
    for rule in rules:
        copy: IgnoreRule = {"path": rule["path"], "reason": rule["reason"]}
        if "checks" in rule:
            copy["checks"] = list(rule["checks"])
        read.append(copy)
    return read


_DESIGN_NOTES = """
# read_ignore_rules — the Author Decides What Is Left Alone

## Purpose
Gives the rules of the author for the files that some checks skip. They stand in `pyproject.toml`, which every library has, so no new
file appears in the skeleton, and each rule carries its reason.

## Where It Stops
Only the checks of a text (a token, `TODO(simplibs)`, a comment, a placeholder, a broken link) use the rules. A file that is missing or differs from its template
is still reported: that is not a deviation of the text, but of the skeleton.

## The Names of the Checks
The key `checks` is validated against `IGNORABLE_CHECKS`, which is given to the validation from here, because the validation must not import from the helpers.
"""
