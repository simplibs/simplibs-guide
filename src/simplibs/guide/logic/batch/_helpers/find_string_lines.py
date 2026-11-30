import ast


def find_string_lines(
    tree: ast.Module,
) -> set[int]:
    """Find the lines that lie inside a string that runs over several lines.

    Args:
        tree: The parsed module.

    Returns:
        The numbers of the lines (from 1) after the first line of every such string, up to and with its last.
    """

    # 1. A string, or an f-string, from one line to another: what lies between belongs to the string
    rows: set[int] = set()
    for node in ast.walk(tree):
        is_string = isinstance(node, ast.JoinedStr) or (isinstance(node, ast.Constant) and isinstance(node.value, (str, bytes)))
        if is_string and node.end_lineno is not None and node.end_lineno > node.lineno:
            rows.update(range(node.lineno + 1, node.end_lineno + 1))

    return rows


_DESIGN_NOTES = """
# find_string_lines - Where the Empty Lines Must Stay

## Purpose
Empty lines are removed from bare code, but an empty line inside a triple-quoted string is part of the string, and removing it would change the program. These are the lines that are not touched.
"""
