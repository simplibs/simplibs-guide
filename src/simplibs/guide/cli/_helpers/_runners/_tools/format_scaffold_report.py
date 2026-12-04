# Outers
from .....logic.scaffold_library import ScaffoldReport


def format_scaffold_report(
    report: ScaffoldReport,
    *,
    dry_run: bool,
) -> list[str]:
    """Turn the report of the writing into lines of text.

    Args:
        report: What the writing did, or would do.
        dry_run: `True` when nothing was written; the lines then say what would happen.

    Returns:
        One line per path, and a last line with the counts.
    """

    # 1. The words of the lines: what was done, or what would be
    if dry_run:
        labels = ("would make folder", "would create", "would overwrite", "would skip (exists)")
    else:
        labels = ("folder made", "created", "overwritten", "skipped (exists)")

    # 2. One line per path, in the order: folders, created, overwritten, skipped
    lines = []
    for label, key in zip(labels, ("folders", "created", "overwritten", "skipped")):
        lines.extend(f"  {label:<20}{path}" for path in report[key])

    # 3. The counts ("1 file created", "2 files created")
    made = len(report["created"])
    files = "1 file" if made == 1 else f"{made} files"
    would = "would be " if dry_run else ""
    counts = (
        f"{files} {would}created, {len(report['overwritten'])} {would}overwritten, {len(report['skipped'])} {would}skipped"
    )
    lines.append(("Dry run, nothing was written: " if dry_run else "Done: ") + counts + ".")

    return lines


_DESIGN_NOTES = """
# format_scaffold_report — the Words of the Report

## Purpose
The report has the same four lists with and without `--dry-run`; only the verbs change ("created" and "would
create", "2 files created" and "2 files would be created"), so the preview
reads like the real run.
"""
