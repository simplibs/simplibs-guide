from pathlib import Path
# Inners
from ._helpers.write_batch import encode_content
from ._validations import raise_batch_write_failed_error, validate_batch_destination
from .types import BatchReport


def write_batch(
    root: Path,
    plan: dict[str, str],
    *,
    dry_run: bool = False,
) -> BatchReport:
    """Write the files of a plan into a folder.

    Args:
        root: The folder the paths of the plan are relative to; it is made if it does not exist.
        plan: The content of every file by its path, as `plan_batch` returns it.
        dry_run: Write nothing, only report what would happen.

    Returns:
        What was written, and which files existed before.

    Raises:
        GuideError: If a path would leave the folder through a link, a folder or a file stands where the other is needed, or the disk refuses a write.
    """

    # 1. The folder itself must be a folder, or must not exist
    root = root.resolve()
    if root.exists() and not root.is_dir():
        raise_batch_write_failed_error(str(root), "it is a file, but a folder is needed")

    # 2. Every destination is checked first, so that a clash never leaves half of a batch
    for path in plan:
        validate_batch_destination(root, path)

    # 3. Which files exist now; they are written again
    overwritten = [path for path in plan if (root / path).exists()]

    # 4. The writing; a preview skips it
    if not dry_run:
        try:
            for path, content in plan.items():
                destination = root / path
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(encode_content(content))
        except OSError as error:
            # 5. The disk refused: a message with the way out, not a traceback
            raise_batch_write_failed_error(str(error.filename or root), error.strerror or str(error))

    return {"folder": str(root), "files": list(plan), "overwritten": overwritten, "written": not dry_run}


_DESIGN_NOTES = """
# write_batch - the Only Place That Touches the Disk

## Purpose
Writes what `plan_batch` planned. The folder and every destination are checked before the first byte is written; a
failure of the disk in the middle is turned into one error whose advice says that the files already written stay and
that running the command again writes the whole batch again.

## Existing Files
A file that exists is written again and named in `overwritten`; this is how the script of the library works, and a
batch is meant to replace the files it names. A folder where a file belongs is refused, never replaced.
"""
