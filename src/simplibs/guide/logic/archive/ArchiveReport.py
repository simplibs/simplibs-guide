from typing import TypedDict


class ArchiveReport(TypedDict):
    """What `archive_folder` did, or would do with `dry_run`.

    Keys:
        folder: The folder that was packed.
        output: The zip that was written, or would be written with `dry_run`.
        files: The paths in the zip, relative to the folder, with `/` as the separator, in the order they are packed.
        written: Whether the zip was written; `False` with `dry_run`.
        size_kb: The size of the zip in kilobytes, rounded up; `0` only when it was not written.
    """

    folder: str
    output: str
    files: list[str]
    written: bool
    size_kb: int


_DESIGN_NOTES = """
# ArchiveReport - the Answer of the Packing

## Purpose
The answer to "what is in the zip". The command prints it; the tests compare it. With `dry_run` the list of files is
the same as without it, so the preview cannot differ from the real run.
"""
