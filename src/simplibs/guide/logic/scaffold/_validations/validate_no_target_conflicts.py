from pathlib import Path
# Outers
from ..ScaffoldPlan import ScaffoldPlan
# Inners
from .raise_target_conflict_error import raise_target_conflict_error


def validate_no_target_conflicts(
    root: Path,
    plan: ScaffoldPlan,
) -> None:
    """Check that no path of the plan clashes with something of another kind on the disk.

    Args:
        root: The folder of the library.
        plan: The folders and the files to write.

    Raises:
        GuideError: If the folder of the library or a part of a path exists as a file where a folder is needed, or a file of the plan exists as a folder.
    """

    # 1. The folder of the library itself must be a folder, or must not exist
    if root.exists() and not root.is_dir():
        raise_target_conflict_error(str(root), "it is a file, but a folder is needed")

    # 2. Every part of a path but the last must be a folder, or must not exist
    for target in [*plan["folders"], *plan["files"]]:
        parts = target.split("/")
        for count in range(1, len(parts)):
            ancestor = root.joinpath(*parts[:count])
            if ancestor.exists() and not ancestor.is_dir():
                raise_target_conflict_error(str(ancestor), "it is a file, but a folder is needed")

    # 3. The last part of a folder must be a folder, the last part of a file must not be one
    for target in plan["folders"]:
        path = root / target
        if path.exists() and not path.is_dir():
            raise_target_conflict_error(str(path), "it is a file, but a folder is needed")
    for target in plan["files"]:
        path = root / target
        if path.is_dir():
            raise_target_conflict_error(str(path), "it is a folder, but a file is needed")


_DESIGN_NOTES = """
# validate_no_target_conflicts — Checked Before the First Write

## Purpose
Walks the whole plan against the disk once. A clash found while writing would leave half a library, so all of them
are looked for first.

## The Folder Itself
The parts of a path are taken below the root, so a file that stands in the place of the library folder would pass
them. It is looked at first.
"""
