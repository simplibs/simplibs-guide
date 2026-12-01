import argparse
from pathlib import Path
# Outers
from ....logic.pack_and_unpack_batches import create_files
# Inners
from ._tools import format_batch_report


def run_create_files_command(
    arguments: argparse.Namespace,
) -> int:
    """Run the command `create-files`: make the files of a batch and print what was made.

    Args:
        arguments: The parsed arguments: `batch`, `folder`, `only`, `dry_run`.

    Returns:
        0 when the files were made (or listed with `--dry-run`).

    Raises:
        GuideError: If the batch file does not exist or cannot be read, the batch has no marker line, a path is wrong or listed twice, or the disk refuses a write.
    """

    # 1. The paths of the arguments, both from where the command is run: `-C` moves the files, not the batch
    folder = Path(arguments.folder).resolve()
    batch = Path(arguments.batch).resolve()

    # 2. Make the files, or only list them, and print the report
    report = create_files(folder, batch, dry_run=arguments.dry_run, allowed_roots=tuple(arguments.only or ()))
    print(*format_batch_report(report, dry_run=arguments.dry_run), sep="\n")

    return 0


_DESIGN_NOTES = """
# run_create_files_command - Make and Report

## Purpose
Everything the user sees of `create-files`. It asks no question: a batch is written by the author for this very
folder, and `--dry-run` shows what it would do, which files it would overwrite among them.

## No Logic of Its Own
`create_files` decides what is written. This function only reads the arguments and prints.
"""
