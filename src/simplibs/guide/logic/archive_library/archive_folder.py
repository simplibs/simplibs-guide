import zipfile
from pathlib import Path
# Inners
from ._validations import validate_archive_folder_exists, validate_archive_output
from .collect_archive_files import collect_archive_files
from .types import ArchiveReport


def archive_folder(
    folder: Path,
    *,
    output: Path | None = None,
    dry_run: bool = False,
) -> ArchiveReport:
    """Pack a folder into a zip, without what git leaves out, or only list what would be packed.

    Args:
        folder: The folder to pack. The paths in the zip start in this folder itself.
        output: The zip to write. `None` for `<folder name>.zip` in the current folder.
        dry_run: `True` to list the files and write nothing.

    Returns:
        The report: the folder, the zip, the packed paths, whether the zip was written and its size in kilobytes, rounded up.

    Raises:
        GuideError: If the folder does not exist or is not a folder, or if the zip to write is the path of a folder.
    """

    # 1. The folder must exist
    folder = folder.resolve()
    validate_archive_folder_exists(folder)

    # 2. The zip: given, or named after the folder and put in the current folder
    zip_path = (output if output is not None else Path.cwd() / f"{folder.name}.zip").resolve()
    validate_archive_output(zip_path)

    # 3. The files, without the zip itself when it lies inside the folder
    files = [path for path in collect_archive_files(folder) if (folder / path).resolve() != zip_path]
    paths = [path.as_posix() for path in files]

    # 4. A preview writes nothing
    if dry_run:
        return {"folder": str(folder), "output": str(zip_path), "files": paths, "written": False, "size_kb": 0}

    # 5. Write the zip
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(folder / path, path.as_posix())

    return {"folder": str(folder), "output": str(zip_path), "files": paths, "written": True, "size_kb": (zip_path.stat().st_size + 1023) // 1024}


_DESIGN_NOTES = """
# archive_folder - One Folder, One Zip

## Purpose
The same work as the script `_create_code_zip.py` of a library, for the command `simplibs-guide zip`: what is left out is
what `.gitignore` leaves out (and `.git`), the paths start in the folder, the order is fixed.

## The Zip Itself
A zip that lies inside the folder is never packed into itself: `*.zip` is left out by name, and the path of the
zip is also compared, so a zip with another name is left out as well.

## The Size
Rounded up, so that a zip that was written never says 0 KB: `0` means that nothing was written.

## The Default Place of the Zip
The current folder: the place the person stands in when typing the command is the place they look for the result.
`output` says another one.
"""
