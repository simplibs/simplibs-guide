from typing import Final


MANUAL_CHECKS: Final[tuple[str, ...]] = (
    "The CHANGELOG section of the version has a real date; a first release also has the five fixed sections.",
    "The tests pass here with the floor met (python -m pytest --cov --cov-report=term-missing), and the CI is green in all its jobs.",
    "dist/, build/ and *.egg-info/ were deleted before the build, and the wheel contains py.typed (python -m build, then python -m zipfile -l dist/*.whl).",
    "The rows of the table in chapter 7 of the structure guide that no check covers agree: the dependencies in the CHANGELOG, the error names, the public names, the helper READMEs, the tests badge.",
    "The repository holds only the ten items; the working files are in __DOC__/ or under names that .gitignore leaves out.",
    "No secret (token, recovery code, password) lies anywhere in the folder.",
)
"""The points of the upload checklist ("Ready for upload", chapter 8 of the structure guide) that no tool can answer. The command prints them after every check, with or without findings."""


_DESIGN_NOTES = """
# MANUAL_CHECKS — What No Tool Can Answer

## Purpose
The points of the checklist "Ready for upload" (chapter 8 of the structure guide) that a check cannot decide: the real
date, a green CI, the content of the wheel, a secret in the history. The command prints them after every check, so a
clean result of the tool is never taken for the whole checklist.

## When a Point Leaves
A point is removed from here when a check starts to answer it.
"""
