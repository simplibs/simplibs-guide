import argparse
from pathlib import Path
# Outers
from ...logic.archive import archive_folder
# Inners
from .format_archive_report import format_archive_report


def run_zip_command(
    arguments: argparse.Namespace,
) -> int:
    """Run the command `zip`: pack a folder into a zip and print what was packed.

    Args:
        arguments: The parsed arguments: `folder`, `output`, `dry_run`.

    Returns:
        0 when the zip was written (or the files were listed with `--dry-run`).

    Raises:
        GuideError: If the folder does not exist, or the zip to write is the path of a folder.
    """

    # 1. The paths of the arguments; no `--output` means the default place of the zip
    folder = Path(arguments.folder).resolve()
    output = Path(arguments.output).resolve() if arguments.output else None

    # 2. Pack, or only list, and print the report
    report = archive_folder(folder, output=output, dry_run=arguments.dry_run)
    print(*format_archive_report(report, dry_run=arguments.dry_run), sep="\n")

    return 0


_DESIGN_NOTES = """
# run_zip_command - Pack and Report

## Purpose
Everything the user sees of `zip`. It asks no question: the zip is one new file, and a zip of the same name is
written again, as the script of a library does.

## No Logic of Its Own
`archive_folder` decides what is packed. This function only reads the arguments and prints.
"""
