from collections.abc import Callable
from pathlib import Path
# Outers
from ...archive import collect_archive_files
from .._validations import (
    raise_batch_nothing_to_pack_error,
    raise_batch_write_failed_error,
    validate_batch_folder_exists,
    validate_batch_max_depth,
    validate_batch_output,
)
from ..BatchBuildReport import BatchBuildReport
# Inners
from .is_within_depth import is_within_depth
from .make_batch_block import make_batch_block
from .MARKER_LINE_REASON import MARKER_LINE_REASON
from .MARKER_PATTERN import MARKER_PATTERN
from .NOT_PYTHON_REASON import NOT_PYTHON_REASON
from .NOT_TEXT_REASON import NOT_TEXT_REASON
from .read_batch_source import read_batch_source


def pack_batch(
    folder: Path,
    *,
    output: Path | None,
    default_suffix: str,
    dry_run: bool,
    max_depth: int | None,
    only_extension: str | None = None,
    shape: Callable[[str], str] | None = None,
    blank_under_marker: bool = False,
) -> BatchBuildReport:
    """Pack the files of a folder into one batch, or only list what would be packed.

    Args:
        folder: The folder to pack. The paths in the batch start in this folder itself.
        output: The batch to write. `None` for `<folder name><default_suffix>` in the current folder.
        default_suffix: The end of the name of the batch when `output` is `None`, for example `_batch.txt`.
        dry_run: `True` to list the files and write nothing.
        max_depth: How many folders deep a file may lie; `0` for the files of the folder itself; `None` for any depth.
        only_extension: Pack only the files with this extension, for example `.py`; `None` for every file.
        shape: What is done to the text of each file before it is packed; it raises `ValueError` for a text it cannot handle, and that file is left out. `None` packs the text as it is.
        blank_under_marker: Whether one empty line stands between a marker line and its content.

    Returns:
        The report: the folder, the batch, the packed paths, the files that were left out with the reason, whether the batch was written and its size in kilobytes, rounded up.

    Raises:
        GuideError: If the folder does not exist, the depth is negative, the batch to write is the path of a folder, no file is left to pack (a real run only), or the disk refuses the write.
    """

    # 1. The folder must exist, and the depth must make sense
    folder = folder.resolve()
    validate_batch_folder_exists(folder)
    validate_batch_max_depth(max_depth)

    # 2. The batch: given, or named after the folder and put in the current folder
    batch_path = (output if output is not None else Path.cwd() / f"{folder.name}{default_suffix}").resolve()
    validate_batch_output(batch_path)

    # 3. The files of the walk, without the batch itself when it lies inside the folder, those that lie too deep and those of another kind
    candidates = [
        path
        for path in collect_archive_files(folder)
        if (folder / path).resolve() != batch_path
        and is_within_depth(path, max_depth)
        and (only_extension is None or path.suffix == only_extension)
    ]

    # 4. Every file is read, shaped and checked: a text goes into a block, the others are left out and named with the reason
    blocks: list[str] = []
    paths: list[str] = []
    skipped: dict[str, str] = {}
    for path in candidates:
        name = path.as_posix()
        text = read_batch_source(folder / path)
        if text is None:
            skipped[name] = NOT_TEXT_REASON
            continue
        if shape is not None:
            try:
                text = shape(text)
            except ValueError:
                skipped[name] = NOT_PYTHON_REASON
                continue
        if MARKER_PATTERN.search(text):
            skipped[name] = MARKER_LINE_REASON
            continue
        paths.append(name)
        blocks.append(make_batch_block(name, text, blank_under_marker=blank_under_marker))

    # 5. A preview writes nothing, and says what it found even when that is nothing
    report: BatchBuildReport = {
        "folder": str(folder),
        "output": str(batch_path),
        "files": paths,
        "skipped": skipped,
        "written": False,
        "size_kb": 0,
    }
    if dry_run:
        return report

    # 6. An empty batch is not written
    if not blocks:
        raise_batch_nothing_to_pack_error(folder, len(skipped))

    # 7. The blocks are separated by one empty line; the disk may refuse, and that is a message, not a traceback
    try:
        batch_path.parent.mkdir(parents=True, exist_ok=True)
        batch_path.write_bytes("\n".join(blocks).encode("utf-8"))
    except OSError as error:
        raise_batch_write_failed_error(str(error.filename or batch_path), error.strerror or str(error))

    report["written"] = True
    report["size_kb"] = (batch_path.stat().st_size + 1023) // 1024
    return report


_DESIGN_NOTES = """
# pack_batch - the Core of Both Packings

## Purpose
What `create_batch` and `create_bare_batch` have in common: the checks, the walk, reading the files, the marker check, the report and the writing. They differ in three things
only, and each is a parameter: which files (`only_extension`), what is done to the text of each (`shape`), and the spacing under a marker line (`blank_under_marker`).

## The Walk Is the Zip's
The files come from `collect_archive_files`, so the lists of what is left out (D2 to D4) are the same as for the zip and stay in one place. This is the one place where `batch` reaches
into `archive`, through its public name.

## What Is Left Out and Why It Is Said
A file that is not UTF-8 text (a picture, a database) cannot be a block. A file that `shape` cannot handle (for example Python that does not parse) is left out too. A file with a line the marker
pattern would cut would be split wrongly when the batch is made into files, so it is left out as well; the marker is looked for in the text that would be packed. Every file that is left out is
named in `skipped` with its reason: nothing is silent, so a batch that is not the whole folder says so. The batch itself is left out by its resolved path, because a `.txt` has no name
pattern like the zip's `*.zip`. Files of another kind than `only_extension` are not selected at all, so they are not "left out" and not listed.

## A Preview and an Empty Batch
A preview never refuses: with nothing to pack it reports an empty list and the files that were left out, so the reason can be seen. Only a real run, which would write an empty batch, raises.
"""
