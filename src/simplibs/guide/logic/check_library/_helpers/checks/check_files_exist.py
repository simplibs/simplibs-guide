from pathlib import Path
# Outers
from ...types import Finding
from .._commons import is_working_file, make_finding


def check_files_exist(
    root: Path,
    expected: dict[str, bytes],
) -> list[Finding]:
    """Check that every file of the skeleton exists.

    Args:
        root: The folder of the library.
        expected: The files of the skeleton: the path and the content (only the paths are used).

    Returns:
        A finding `missing-file` for each file that is not there; the working files are not required.
    """

    # 1. The files of the repository that are not on the disk
    return [
        make_finding("missing-file", target, "the file of the skeleton does not exist")
        for target in expected
        if not is_working_file(target) and not (root / target).is_file()
    ]


_DESIGN_NOTES = """
# check_files_exist — the Skeleton Is There

## Purpose
The manifest is the list of what a library has. The working files (the tools copied into the root, and everything in `__DOC__/`) are not part of the repository, so
their absence is not a problem.
"""
