from typing import TypedDict


class BatchBuildReport(TypedDict):
    """What `create_batch` did, or would do with `dry_run`.

    Keys:
        folder: The folder that was packed, as an absolute path.
        output: The batch that was written, or would be written with `dry_run`, as an absolute path.
        files: The paths in the batch, relative to the folder and written with `/`, in the order they are packed.
        skipped: The files that were left out, by path, with the reason, in the order of the walk.
        written: Whether the batch was written; `False` with `dry_run`.
        size_kb: The size of the batch in kilobytes, rounded up; `0` only when it was not written.
    """

    folder: str
    output: str
    files: list[str]
    skipped: dict[str, str]
    written: bool
    size_kb: int


_DESIGN_NOTES = """
# BatchBuildReport - What Went into a Batch and What Did Not

## Purpose
The answer to "what was packed". `files` keeps the order of the batch, `skipped` names every file that was left out and why, so that a batch that is
not the whole folder says so instead of looking complete. With `dry_run` the report is the same as without it, except for `written` and `size_kb`.
"""
