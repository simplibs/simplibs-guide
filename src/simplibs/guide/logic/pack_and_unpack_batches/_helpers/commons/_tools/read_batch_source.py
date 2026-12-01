from pathlib import Path


def read_batch_source(
    path: Path,
) -> str | None:
    """Read a file as the text of a block.

    Args:
        path: The file to read.

    Returns:
        The text with LF as the line end, or `None` when the file is binary, is not UTF-8 or cannot be read.
    """

    # 1. A zero byte means binary; text that is not valid UTF-8 or a file the disk refuses is not a block either
    try:
        data = path.read_bytes()
        if b"\0" in data:
            return None
        text = data.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None

    # 2. The line end is always LF, so the batch is the same on every system
    return text.replace("\r\n", "\n")


_DESIGN_NOTES = """
# read_batch_source - a File as the Text of a Block

## Purpose
Reads one file for the batch, or says that it is not text. The reason is always the same phrase (`NOT_TEXT_REASON`), so the three failures are one answer.

## The BOM
It is kept, as an ordinary character at the start of the text. It sits after the marker line in the batch, so it never hides a marker, and the file comes back with it.
"""
