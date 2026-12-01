from typing import Any


def get_project_table(
    data: dict[str, Any],
) -> dict[str, Any]:
    """Take the table `[project]` from the data of `pyproject.toml`.

    Args:
        data: The content of the file, as `read_pyproject` gives it.

    Returns:
        The table `[project]`; an empty one if it is missing or is not a table.
    """

    # 1. A damaged file is a finding of the check, never a crash
    project = data.get("project")
    return project if isinstance(project, dict) else {}


_DESIGN_NOTES = """
# get_project_table — a Table That May Not Be One

## Purpose
`project = "x"` is valid TOML, and then `.get` on the value would fail. Both checks that read `[project]` take the
table through this function, so a damaged file gives the same empty table to both and ends in a finding.
"""
