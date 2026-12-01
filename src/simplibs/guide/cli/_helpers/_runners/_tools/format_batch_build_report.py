# Outers
from .....logic.pack_and_unpack_batches import BatchBuildReport


def format_batch_build_report(
    report: BatchBuildReport,
    *,
    dry_run: bool,
) -> list[str]:
    """Turn the report of a packing into a batch into lines of text.

    Args:
        report: What `create_batch` did.
        dry_run: Whether it was only a preview.

    Returns:
        One line per file that was left out; with `dry_run` also the packed paths first; and a closing line with the count (and the size, when written).
    """

    # 1. The files that were left out, one line each with the reason, and the count for the closing line
    left_out = [f"Left out: {path} ({reason})" for path, reason in report["skipped"].items()]
    count = len(report["files"])
    files = "1 file" if count == 1 else f"{count} files"
    tail = f", {len(left_out)} left out" if left_out else ""

    # 2. A preview lists the paths and says where the batch would be written
    if dry_run:
        return [*report["files"], *left_out, "", f"Dry run: {files} would be packed into {report['output']}{tail}"]

    # 3. The real run: what was left out, then one line with the count and the size
    return [*left_out, f"Packed {files} ({report['size_kb']} KB) into {report['output']}{tail}"]


_DESIGN_NOTES = """
# format_batch_build_report - the Report as Lines

## Purpose
The printing of `create_batch`. The files that were left out are named before the closing line, so the last line is always the summary, and a batch that is not the whole
folder says so in it.
"""
