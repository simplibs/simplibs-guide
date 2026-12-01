from typing import NoReturn
# Outers
from ....exceptions import GuideError


def _raise_target_conflict_error(
    path: str,
    problem: str,
) -> NoReturn:
    """Raise the error for a path of the plan that clashes with something on the disk.

    Args:
        path: The path on the disk that clashes.
        problem: One short clause: what is there and what was expected.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; nothing has been written yet
    raise GuideError(
        error_name="GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR",
        what=f"A path of the new library clashes with something on the disk: {problem}.",
        value=path,
        expected="a path that is free, or already of the kind the library needs",
        how_to_fix=(
            "Move or rename what stands there; no file of the library has been written.",
            "Or make the library in another folder.",
        ),
    )


_DESIGN_NOTES = """
# _raise_target_conflict_error — a File Where a Folder Belongs

## Purpose
`--force` overwrites files, never replaces a folder by a file or the other way round, so this stops the whole
writing before it begins.
"""
