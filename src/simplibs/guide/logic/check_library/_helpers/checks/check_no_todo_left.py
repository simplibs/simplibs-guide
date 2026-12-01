# Outers
from ...types import Finding
# Inners
from ._constants import TODO_PATTERN
from ._tools import scan_texts


def check_no_todo_left(
    texts: dict[str, str],
) -> list[Finding]:
    """Check that no `TODO(simplibs)` is left in any text file.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        A finding `todo-left` for each file that holds one, with the count and the first line.
    """

    # 1. The whole folder is searched, as the checklist says
    return scan_texts(texts, TODO_PATTERN, "todo-left", "`TODO(simplibs)`")


_DESIGN_NOTES = """
# check_no_todo_left — Nothing Unfinished

## Purpose
Searches every text file, as the checklist asks ("a search of the whole repository"). One finding per file keeps the
list short; it says how many there are and where the first one is.
"""
