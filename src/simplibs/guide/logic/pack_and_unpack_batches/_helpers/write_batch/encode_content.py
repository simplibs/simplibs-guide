def encode_content(
    content: str,
) -> bytes:
    """Turn the content of a file into the bytes that are written.

    Args:
        content: The content as `split_batch` cut it, without the empty lines around it.

    Returns:
        UTF-8 bytes: an empty content stays empty (for example `py.typed`); any other ends with one newline.
    """

    # 1. The line end is always `\n`, so the file is the same on every system
    return (content + "\n" if content else "").encode("utf-8")


_DESIGN_NOTES = """
# encode_content - Empty Stays Empty

## Purpose
`py.typed` and every other empty file of a library must be empty on the disk, not one blank line. A file with any
content ends with exactly one newline, however many empty lines the batch had after it.
"""
