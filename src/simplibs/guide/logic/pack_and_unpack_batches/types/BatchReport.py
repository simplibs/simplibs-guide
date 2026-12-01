from typing import TypedDict


class BatchReport(TypedDict):
    """What `write_batch` did, or would do with `dry_run`.

    Keys:
        folder: The folder the files belong to, as an absolute path.
        files: Every file of the batch, relative to the folder and written with `/`, in the order of the batch.
        overwritten: The files among them that existed before and were written again.
        written: `True` when the files are on the disk, `False` for a preview with `dry_run`.
    """

    folder: str
    files: list[str]
    overwritten: list[str]
    written: bool


_DESIGN_NOTES = """
# BatchReport - What Happened to the Files of a Batch

## Purpose
The answer to "what was made". One list keeps the order of the batch, the other says which of them already existed, so
the printing can say `Created` or `Overwritten` for each file in the order the author wrote them. With `dry_run` the
report is the same as without it, except for `written`, so the preview cannot differ from the real run.
"""
