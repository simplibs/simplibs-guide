from pathlib import Path
# Inners
from ._helpers import pack_batch
from .BatchBuildReport import BatchBuildReport


def create_batch(
    folder: Path,
    *,
    output: Path | None = None,
    dry_run: bool = False,
    max_depth: int | None = None,
) -> BatchBuildReport:
    """Pack the text files of a folder into one batch, or only list what would be packed.

    Args:
        folder: The folder to pack. The paths in the batch start in this folder itself.
        output: The batch to write. `None` for `<folder name>_batch.txt` in the current folder.
        dry_run: `True` to list the files and write nothing.
        max_depth: How many folders deep a file may lie; `0` for the files of the folder itself; `None` for any depth.

    Returns:
        The report: the folder, the batch, the packed paths, the files that were left out with the reason, whether the batch was written and its size in kilobytes, rounded up.

    Raises:
        GuideError: If the folder does not exist, the depth is negative, the batch to write is the path of a folder, no file is left to pack (a real run only), or the disk refuses the write.
    """

    # 1. Every text file, whole: the packing needs no filter and no shaping
    return pack_batch(folder, output=output, default_suffix="_batch.txt", dry_run=dry_run, max_depth=max_depth)


_DESIGN_NOTES = """
# create_batch - the Reverse of create_files

## Purpose
All the text files of a folder in one text, each under a marker line `# >>> relative/path`: a copy of a folder to carry to another library, a snapshot before a risky
change, a text that diffs well. `create_files` makes the files of such a text; this makes the text of the files. The work is `pack_batch`; this is the whole variant of it.

## The Way Back
The content of each block is written as `split_batch` will read it: without the empty lines around it, and with LF as the line end. A file that has empty lines at its edges
or no final newline comes back normalized; an empty file stays empty. The key test packs a folder, makes the files again and compares them with that rule.
"""
