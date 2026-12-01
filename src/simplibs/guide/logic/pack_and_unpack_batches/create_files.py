from collections.abc import Collection
from pathlib import Path
# Inners
from ._helpers.create_files import read_batch_text
from .plan_batch import plan_batch
from .types import BatchReport
from .write_batch import write_batch


def create_files(
    folder: Path,
    batch: Path,
    *,
    dry_run: bool = False,
    allowed_roots: Collection[str] = (),
) -> BatchReport:
    """Read a batch file and make its files in a folder.

    Args:
        folder: The folder the files are made in (`.` for the current one); it is made if it does not exist.
        batch: The batch file; a relative path is taken from where the caller stands, not from the folder.
        dry_run: Write nothing, only report what would happen.
        allowed_roots: The first folders a path may start with; empty means any.

    Returns:
        What was written, and which files existed before.

    Raises:
        GuideError: If the batch file does not exist or cannot be read, the batch has no marker line, a path is wrong or listed twice, or the disk refuses a write.
    """

    # 1. The folder is resolved, so that `.` has the name of the folder it stands for; the batch is resolved from where the caller stands
    root = folder.resolve()
    batch_path = batch.resolve()

    # 2. The plan, then the writing
    plan = plan_batch(read_batch_text(batch_path), allowed_roots=allowed_roots)
    return write_batch(root, plan, dry_run=dry_run)


_DESIGN_NOTES = """
# create_files - the Script as a Function

## Purpose
What `_create_files.py` does, for any folder: read the batch, plan it, write it. The commands call this; the two
steps stay exported for a caller that wants to look at the plan.

## The Batch Is Always Named
The caller gives the batch; the function looks for nothing by itself, and it never reads or runs anything from `__DOC__/_tools/`. A relative
path is resolved from where the caller stands, and the folder the files are made in is a separate argument, as with `git -C`. The script
`_create_files.py` of a library has its own default, the batch next to itself; this function has none.
"""
