from pathlib import Path
# Inners
from ._helpers.commons import pack_batch
from ._helpers.create_bare_batch import strip_python_source
from .types import BatchBuildReport


def create_bare_batch(
    folder: Path,
    *,
    output: Path | None = None,
    dry_run: bool = False,
    max_depth: int | None = None,
) -> BatchBuildReport:
    """Pack the Python code of a folder into one batch, without comments, docstrings and design notes, or only list what would be packed.

    Args:
        folder: The folder to pack. The paths in the batch start in this folder itself.
        output: The batch to write. `None` for `<folder name>_bare_batch.txt` in the current folder.
        dry_run: `True` to list the files and write nothing.
        max_depth: How many folders deep a file may lie; `0` for the files of the folder itself; `None` for any depth.

    Returns:
        The report: the folder, the batch, the packed paths, the files that were left out with the reason, whether the batch was written and its size in kilobytes, rounded up.

    Raises:
        GuideError: If the folder does not exist, the depth is negative, the batch to write is the path of a folder, no file is left to pack (a real run only), or the disk refuses the write.
    """

    # 1. Only the `.py` files, each stripped, with one empty line under its marker line
    return pack_batch(
        folder,
        output=output,
        default_suffix="_bare_batch.txt",
        dry_run=dry_run,
        max_depth=max_depth,
        only_extension=".py",
        shape=strip_python_source,
        blank_under_marker=True,
    )


_DESIGN_NOTES = """
# create_bare_batch - the Code Alone

## Purpose
The Python code of a folder for an AI, to save credit: only the `.py` files, each without its comments, docstrings and design notes (`strip_python_source`), one under the other, each under its
marker line. The work is `pack_batch`; this is the bare variant of it.

## Lossy on Purpose
The text is for reading, never for making files from: the words are gone, a file that has nothing left stays as its marker line only (so the structure is still seen), and a file that does not parse
is left out and named. The output is named `_bare_batch.txt`, so it cannot be taken for the whole batch that `create_files` can unpack.
"""
