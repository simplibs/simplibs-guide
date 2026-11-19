# Outers
from ..Finding import Finding


def make_finding(
    check: str,
    path: str,
    message: str,
) -> Finding:
    """Build a finding with its id.

    Args:
        check: The name of the check, such as `missing-file`.
        path: The file the problem is in, relative to the library folder.
        message: One sentence that says what is wrong.

    Returns:
        The finding; its id is `<check>:<path>`.
    """

    # 1. The id is the check and the path, so it is the same in every run
    return {"id": f"{check}:{path}", "check": check, "path": path, "message": message}


_DESIGN_NOTES = """
# make_finding — a Problem with a Name That Stays

## Purpose
The one place where a `Finding` is made, so every check gives it the same keys. The id is `<check>:<path>`. It holds
no number and no text of the message, so the same problem has the same id in every run and the lists can be compared.
"""
