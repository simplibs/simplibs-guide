import argparse
from pathlib import Path
# Outers
from ...logic.batch import create_bare_batch
# Inners
from .format_batch_build_report import format_batch_build_report


def run_create_bare_batch_command(
    arguments: argparse.Namespace,
) -> int:
    """Run the command `create-bare-batch`: pack the Python code of a folder into one batch and print what was packed.

    Args:
        arguments: The parsed arguments: `folder`, `output`, `dry_run`, `max_depth`.

    Returns:
        0 when the batch was written (or the files were listed with `--dry-run`).

    Raises:
        GuideError: If the folder does not exist, the depth is negative, the batch to write is the path of a folder, no file is left to pack, or the disk refuses the write.
    """

    # 1. The paths of the arguments; no `--output` means the default place of the batch
    folder = Path(arguments.folder).resolve()
    output = Path(arguments.output).resolve() if arguments.output else None

    # 2. Pack, or only list, and print the report
    report = create_bare_batch(folder, output=output, dry_run=arguments.dry_run, max_depth=arguments.max_depth)
    print(*format_batch_build_report(report, dry_run=arguments.dry_run), sep="\n")

    return 0


_DESIGN_NOTES = """
# run_create_bare_batch_command - the Command create-bare-batch

## Purpose
Reads the arguments, calls `create_bare_batch` and prints, with the same report lines as `create-batch`. The command holds no logic of its own.
"""
