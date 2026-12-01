import tomllib
from typing import Any


def read_pyproject(
    text: str,
) -> dict[str, Any] | None:
    """Read the text of `pyproject.toml` as TOML.

    Args:
        text: The text of the file.

    Returns:
        The content, or `None` if the text is not valid TOML.
    """

    # 1. A file that cannot be read is a finding of the check, not an error of the tool
    try:
        return tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        return None


_DESIGN_NOTES = """
# read_pyproject — a Broken File Is a Finding, Not a Crash

## Purpose
Reads the text as TOML and gives `None` when it is not valid TOML. What `None` means is decided by each check:
`check_version_agrees` reports the unreadable file, `check_python_agrees` has nothing to compare and says nothing.

## What It Does Not Check
Only the syntax. The shape of the content (is `[project]` a table) is the business of `get_project_table`.
"""
