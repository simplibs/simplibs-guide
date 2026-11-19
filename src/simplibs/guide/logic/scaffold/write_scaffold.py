from pathlib import Path
# Inners
from ._validations import raise_write_failed_error, validate_no_target_conflicts
from .ScaffoldPlan import ScaffoldPlan
from .ScaffoldReport import ScaffoldReport


def write_scaffold(
    root: Path,
    plan: ScaffoldPlan,
    *,
    force: bool = False,
    dry_run: bool = False,
) -> ScaffoldReport:
    """Write the plan into a folder.

    Args:
        root: The folder of the library; it is made if it does not exist.
        plan: The folders and the files to write.
        force: Overwrite the files that exist; without it they are skipped.
        dry_run: Write nothing, only report what would happen.

    Returns:
        What was made, overwritten and skipped.

    Raises:
        GuideError: If a path of the plan clashes with something on the disk (a file where a folder belongs, or the other way round), or if the disk refuses a write.
    """

    # 1. Nothing is written when a path clashes
    validate_no_target_conflicts(root, plan)

    report: ScaffoldReport = {"folders": [], "created": [], "overwritten": [], "skipped": []}

    try:
        # 2. The folders that no file would make
        for folder in plan["folders"]:
            if not (root / folder).is_dir():
                report["folders"].append(folder)
                if not dry_run:
                    (root / folder).mkdir(parents=True, exist_ok=True)

        # 3. The files: an existing one is skipped, unless `force` says to overwrite it
        for target, content in plan["files"].items():
            path = root / target
            if path.exists():
                if not force:
                    report["skipped"].append(target)
                    continue
                report["overwritten"].append(target)
            else:
                report["created"].append(target)
            if not dry_run:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
    except OSError as error:
        # 4. The disk refused: a message with the way out, not a traceback
        raise_write_failed_error(str(error.filename or root), error.strerror or str(error))

    return report


_DESIGN_NOTES = """
# write_scaffold — the Only Place That Touches the Disk

## Purpose
The report is built by the same loop whether the files are written or not, so `dry_run` cannot show something the
real run would not do.

## Existing Files
An author's file is never overwritten by accident: the default is to skip it and say so. `force` is the one switch
that changes it, and then every overwritten path is named in the report.

## A Refused Write
A folder without rights, a full disk or a path in place of the folder end in an `OSError`. It becomes a `GuideError`
that names the path and says that the next run skips what was already written.

## Bytes
`write_bytes` writes the content as it is, so the line ends of the templates (LF) survive on Windows too.
"""
