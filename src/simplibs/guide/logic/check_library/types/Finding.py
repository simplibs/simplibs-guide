from typing import TypedDict


class Finding(TypedDict):
    """One problem that a check found.

    Keys:
        id: The name of the check and the path, `missing-file:README.md`; the same problem has the same id in every run.
        check: The name of the check, `missing-file`.
        path: The file the problem is in, relative to the library folder, written with `/`.
        message: One sentence that says what is wrong.
    """

    id: str
    check: str
    path: str
    message: str


_DESIGN_NOTES = """
# Finding — a Problem with a Name That Stays

## Purpose
The id is built from the check and the path, not from a number, so a list of findings can be compared with an
earlier one and a test can name the problem it expects.
"""
