from collections.abc import Collection
from pathlib import Path
# Inners
from ._helpers import DEFAULT_BATCH_NAME, read_batch_text
from .BatchReport import BatchReport
from .plan_batch import plan_batch
from .write_batch import write_batch


def create_files(
    folder: Path,
    batch: Path | None = None,
    *,
    dry_run: bool = False,
    allowed_roots: Collection[str] = (),
) -> BatchReport:
    """Read a batch file and make its files in a folder.

    Args:
        folder: The folder the files are made in (`.` for the current one); it is made if it does not exist.
        batch: The batch file; `None` for `_create_files_batch.txt` in the folder.
        dry_run: Write nothing, only report what would happen.
        allowed_roots: The first folders a path may start with; empty means any.

    Returns:
        What was written, and which files existed before.

    Raises:
        GuideError: If the batch file does not exist or cannot be read, the batch has no marker line, a path is wrong or listed twice, or the disk refuses a write.
    """

    # 1. The folder is resolved, so that `.` has the name of the folder it stands for; the default batch lies in it
    root = folder.resolve()
    batch_path = batch.resolve() if batch is not None else root / DEFAULT_BATCH_NAME

    # 2. The plan, then the writing
    plan = plan_batch(read_batch_text(batch_path), allowed_roots=allowed_roots)
    return write_batch(root, plan, dry_run=dry_run)


_DESIGN_NOTES = """
# create_files - the Script as a Function

## Purpose
What `_create_files.py` does, for any folder: read the batch, plan it, write it. The commands call this; the two
steps stay exported for a caller that wants to look at the plan.

## Where the Batch Is
A batch named by the caller is resolved from where the caller stands. Without a name, the batch is the file
`_create_files_batch.txt` in the folder, the place the script of a library looks in.
"""
