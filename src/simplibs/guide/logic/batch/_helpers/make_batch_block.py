def make_batch_block(
    path: str,
    text: str,
    *,
    blank_under_marker: bool = False,
) -> str:
    """Make the block of one file: its marker line and its content.

    Args:
        path: The path of the file, relative to the packed folder, written with `/`.
        text: The text of the file, with LF as the line end.
        blank_under_marker: Whether one empty line stands between the marker line and the content.

    Returns:
        The marker line, then the content written as `split_batch` will read it, and one line end; only the marker line for an empty content.
    """

    # 1. The content as the splitting will see it: without the empty lines around it
    content = text.strip("\n")

    # 2. An empty content is only the marker line, an empty file (for example `py.typed`)
    if not content:
        return f"# >>> {path}\n"

    # 3. The marker line, the gap that was asked for, the content
    gap = "\n" if blank_under_marker else ""
    return f"# >>> {path}\n{gap}{content}\n"


_DESIGN_NOTES = """
# make_batch_block - One File in a Batch

## Purpose
The reverse of one step of `split_batch`: a marker line and the content under it. The edges of the content are cleaned the way the splitting cleans them, so what is written is
what comes back, and the batch carries no empty lines that would only be thrown away.

## The Gap
The whole variant puts the content right under the marker line. The bare variant (code to read, not to make files from) leaves one empty line under it, so the address stands apart.
"""
