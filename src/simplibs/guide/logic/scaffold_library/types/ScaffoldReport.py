from typing import TypedDict


class ScaffoldReport(TypedDict):
    """What `write_scaffold` did, or would do with `dry_run`.

    Keys:
        folders: The folders that were made.
        created: The files that did not exist and were written.
        overwritten: The files that existed and were written again (only with `force`).
        skipped: The files that existed and were left as they are.
    """

    folders: list[str]
    created: list[str]
    overwritten: list[str]
    skipped: list[str]


_DESIGN_NOTES = """
# ScaffoldReport — Four Lists

## Purpose
The answer to "what happened to each path". The command prints it; the tests compare it. With `dry_run` the report is
the same as without it, so the preview cannot differ from the real run.
"""
