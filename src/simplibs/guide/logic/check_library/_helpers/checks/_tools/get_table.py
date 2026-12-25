from typing import Any


def get_table(
    data: dict[str, Any],
    *keys: str,
) -> dict[str, Any]:
    """Take a nested table from the data of `pyproject.toml`.

    Args:
        data: The content of the file, as `read_pyproject` gives it.
        keys: The names of the tables, from the outer one.

    Returns:
        The table; an empty one if a step is missing or is not a table.
    """

    # 1. A damaged file is a finding of the check, never a crash
    for key in keys:
        data = data.get(key)
        if not isinstance(data, dict):
            return {}
    return data


_DESIGN_NOTES = """
# get_table — a Nested Table That May Not Be One

## Purpose
The sister of `get_project_table` for the deeper tables of `[tool]`.
"""
