from typing import NotRequired, TypedDict


class IgnoreRule(TypedDict):
    """One rule of `[[tool.simplibs-guide.check.ignore]]`: files that some checks leave out, and why.

    Keys:
        path: A pattern relative to the library folder, written with `/`; `*` stands for a part of a name and `**` for any folders.
        reason: Why the files may keep what the checks would report; the author writes it for the next reader.
        checks: The names of the checks that leave the files out (see `IGNORABLE_CHECKS`); without it, the four searches for something left (`DEFAULT_IGNORED_CHECKS`).
    """

    path: str
    reason: str
    checks: NotRequired[list[str]]


_DESIGN_NOTES = """
# IgnoreRule — a Deviation with Its Reason

## Purpose
The parts of a rule that leaves files out of some checks. The reason is required: a deviation without a reason is forgotten,
and a reader of `pyproject.toml` sees why the files are left alone.

## The Optional `checks`
Without it a rule means what it always meant (the four searches for something left), so a `pyproject.toml` written before the check of the links
does not change its meaning. The check of the links applies to a file only when a rule names it.
"""
