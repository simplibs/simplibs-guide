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
