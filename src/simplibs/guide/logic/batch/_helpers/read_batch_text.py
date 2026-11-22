from pathlib import Path
# Outers
from .._validations import raise_batch_missing_error, raise_batch_unreadable_error


def read_batch_text(
    path: Path,
) -> str:
    """Read the text of a batch file.

    Args:
        path: The batch file.

    Returns:
        The text, decoded as UTF-8; a BOM at the start of the file is dropped.

    Raises:
        GuideError: If the file does not exist, or cannot be read or decoded.
    """

    # 1. A missing file has its own message, with the default name in it
    if not path.is_file():
        raise_batch_missing_error(path)

    # 2. A file that cannot be read (rights) or is not UTF-8 is a message, not a traceback;
    # `utf-8-sig` also drops the BOM that some editors write at the start, which would hide the first marker
    try:
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise_batch_unreadable_error(str(path), str(error))


_DESIGN_NOTES = """
# read_batch_text - the One Read of the Batch File

## Purpose
The batch is the only file this domain reads. The line ends are read as the script reads them (`\\r\\n` becomes `\\n`),
so a batch written on Windows cuts into the same contents.

## The BOM
Some editors write the mark of the byte order (BOM) at the start of a UTF-8 file. Read as a part of the first line,
it would make the first marker no marker, and its file would be dropped without a word. `utf-8-sig` drops it, as
the script `_create_files.py` does it. A BOM anywhere else in the text stays: it is text.
"""
