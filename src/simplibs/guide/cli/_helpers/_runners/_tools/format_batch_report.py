# Outers
from .....logic.pack_and_unpack_batches import BatchReport


def format_batch_report(
    report: BatchReport,
    *,
    dry_run: bool,
) -> list[str]:
    """Turn the report of a batch into lines of text.

    Args:
        report: What `create_files` did.
        dry_run: Whether it was only a preview.

    Returns:
        One line per file, in the order of the batch, an empty line and a closing line with the count.
    """

    # 1. The words of the lines: what was done, or what would be
    created, overwritten = ("Would create", "Would overwrite") if dry_run else ("Created", "Overwritten")

    # 2. One line per file, in the order of the batch
    existing = set(report["overwritten"])
    lines = [f"{overwritten if path in existing else created}: {path}" for path in report["files"]]

    # 3. The closing line
    count = len(report["files"])
    files = "1 file" if count == 1 else f"{count} files"
    lines.append("")
    lines.append(f"Dry run, nothing written: {files} planned." if dry_run else f"Finished: {files} processed.")

    return lines


_DESIGN_NOTES = """
# format_batch_report - the Words of a Batch

## Purpose
The lines are the same as the ones of the script `_create_files.py` (`Created: path`, `Would overwrite: path`, the
closing line), so a person who knows one knows the other.
"""
