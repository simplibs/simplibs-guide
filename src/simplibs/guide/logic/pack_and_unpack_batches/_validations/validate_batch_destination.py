from pathlib import Path
# Inners
from .raise_batch_path_invalid_error import raise_batch_path_invalid_error


def validate_batch_destination(
    root: Path,
    path: str,
) -> None:
    """Check that a file of the batch can be written where its path says.

    Args:
        root: The folder the batch is written into, already resolved.
        path: The path of the file, relative to the folder and written with `/`, as `parse_batch_path` returns it.

    Raises:
        GuideError: If a part above the file exists as a file, the file exists as a folder, or the place the path really leads to (through a link) is outside the folder.
    """

    # 1. Every part above the file must be a folder, or must not exist
    parts = path.split("/")
    for count in range(1, len(parts)):
        ancestor = root.joinpath(*parts[:count])
        if ancestor.exists() and not ancestor.is_dir():
            raise_batch_path_invalid_error(path, f"`{'/'.join(parts[:count])}` is a file, but a folder is needed")

    # 2. A link inside the folder may lead out of it; the real place counts
    destination = (root / path).resolve()
    if not destination.is_relative_to(root):
        raise_batch_path_invalid_error(path, "it leads out of the folder through a link")

    # 3. A file must not take the place of a folder
    if destination.is_dir():
        raise_batch_path_invalid_error(path, "a folder of that name exists")


_DESIGN_NOTES = """
# validate_batch_destination - Checked Before the First Write

## Purpose
Walks one path against the disk. `write_batch` calls it for every file before it writes any, so a clash found late
cannot leave half of a batch. The text of a path is checked earlier (`parse_batch_path`); only the disk can tell about
a link, so that check is here.
"""
