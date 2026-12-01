from collections.abc import Collection
# Inners
from ._raise_check_ignore_invalid_error import _raise_check_ignore_invalid_error


def validate_ignore_rules(
    value: object,
    known_checks: Collection[str],
) -> None:
    """Check that the rules of `[tool.simplibs-guide.check]` are written as expected.

    Args:
        value: What stands under the key `ignore`.
        known_checks: The names of the checks that a rule may leave its files out of.

    Raises:
        GuideError: If it is not an array of tables, a table has another key than `path`, `reason` and `checks`, or lacks a `path` or a `reason`, a `path` or a `reason` is not a text
            or is empty, a `path` is absolute, has a backslash or an up-step, or `checks` is not a list of at least one name that is in `known_checks`.
    """

    # 1. The rules are an array of tables
    if not isinstance(value, list):
        _raise_check_ignore_invalid_error("`ignore` must be an array of tables", value)

    for rule in value:
        # 2. Each rule is a table with a `path`, a `reason` and, if needed, `checks`, and nothing else, so that a typo does not pass
        if not isinstance(rule, dict):
            _raise_check_ignore_invalid_error("a rule must be a table with a `path` and a `reason`", rule)
        if set(rule) - {"path", "reason", "checks"}:
            _raise_check_ignore_invalid_error("a rule has only a `path`, a `reason` and, if needed, `checks`", rule)
        for key in ("path", "reason"):
            if not isinstance(rule.get(key), str) or not rule[key].strip():
                _raise_check_ignore_invalid_error(f"a rule needs a `{key}` that is a text and is not empty", rule)

        # 3. The pattern is relative to the library folder and written with `/`
        path = rule["path"]
        if path.startswith("/") or "\\" in path or ".." in path.split("/"):
            _raise_check_ignore_invalid_error("a `path` is relative to the library folder, is written with `/` and has no `..`", rule)

        # 4. The names of the checks are known ones, so that a typo does not leave a file out of nothing
        if "checks" in rule:
            names = rule["checks"]
            if not isinstance(names, list) or not names or any(not isinstance(name, str) or name not in known_checks for name in names):
                _raise_check_ignore_invalid_error(f"`checks` is a list of at least one name, each one of: {', '.join(known_checks)}", rule)


_DESIGN_NOTES = """
# validate_ignore_rules — the Shape of the Rules

## Purpose
`tomllib` accepts any TOML, and a rule that is a text where a table should be would end in a `KeyError`. The shape is checked once, here, and every
mistake ends in the same error with the rule that is wrong.

## Why So Strict
A rule that is read wrong could leave a file out of a check that should search it. So a key that is not `path`, `reason` or `checks` is refused (a typo such as
`reasn` does not pass as a rule without a reason), so is a `path` that leaves the library folder, and so is a name of a check that does not exist.

## Why the Names Are a Parameter
The list of the names stands in the helpers, and the helpers import this function. Importing the list here would be a cycle, so the caller gives it.
"""
