# Outers
from .....logic.archive_library import ArchiveReport


def format_archive_report(
    report: ArchiveReport,
    *,
    dry_run: bool,
) -> list[str]:
    """Turn the report of a packing into lines of text.

    Args:
        report: What `archive_folder` did.
        dry_run: Whether it was only a preview.

    Returns:
        With `dry_run` the packed paths and a closing line with their count; otherwise one line with the count, the size and the zip.
    """

    # 1. The count in words ("1 file", "2 files"); a preview lists the paths and says where the zip would be written
    count = len(report["files"])
    files = "1 file" if count == 1 else f"{count} files"
    if dry_run:
        return [*report["files"], "", f"Dry run: {files} would be packed into {report['output']}"]

    # 2. The real run is one line
    return [f"Packed {files} ({report['size_kb']} KB) into {report['output']}"]


_DESIGN_NOTES = """
# format_archive_report - the Words of a Packing

## Purpose
The lines are the same as the ones of the script `_create_code_zip.py`, so a person who knows one command knows the other.
"""
