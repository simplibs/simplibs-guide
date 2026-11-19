from datetime import date
from pathlib import Path
# Inners
from .ScaffoldReport import ScaffoldReport
from .plan_scaffold import plan_scaffold
from .write_scaffold import write_scaffold


def scaffold_library(
    folder: Path,
    *,
    force: bool = False,
    dry_run: bool = False,
    year: int | None = None,
    templates_root: Path | None = None,
) -> ScaffoldReport:
    """Make the files of a new library in its folder; the name of the library is the name of the folder.

    Args:
        folder: The folder of the library (`.` for the current one); it is made if it does not exist.
        force: Overwrite the files that exist; without it they are skipped.
        dry_run: Write nothing, only report what would happen.
        year: The year for the token `YEAR`; `None` for the current year.
        templates_root: The folder with `MANIFEST.toml` and the templates; `None` for those of the installed package.

    Returns:
        What was made, overwritten and skipped.

    Raises:
        GuideError: If the name of the folder is not valid, the templates are broken, a path clashes with something on the disk, or the disk refuses a write.
    """

    # 1. The folder is resolved, so that `.` has the name of the folder it stands for
    root = folder.resolve()

    # 2. The plan, then the writing
    plan = plan_scaffold(root.name, year if year is not None else date.today().year, templates_root)
    return write_scaffold(root, plan, force=force, dry_run=dry_run)


_DESIGN_NOTES = """
# scaffold_library — the Two Steps in One Call

## Purpose
What the command `new` does when it does not need to stop between the plan and the writing.

## The Name
`root.name` after `resolve()`: the library is named by its folder, and `.` is the folder the shell stands in.
"""
