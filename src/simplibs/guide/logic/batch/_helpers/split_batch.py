# Outers
from .._validations import raise_batch_empty_error
# Inners
from .MARKER_PATTERN import MARKER_PATTERN


def split_batch(
    text: str,
) -> list[tuple[str, str]]:
    """Cut the text of a batch into its blocks.

    Args:
        text: The text of the batch.

    Returns:
        For each marker line, in order: the path as it was written after the marker, without the spaces or the line end after it, and the content up to the next marker, without the empty lines around it.

    Raises:
        GuideError: If the text has no marker line.
    """

    # 1. Without a marker there is no file; a text of another kind must not pass quietly
    matches = list(MARKER_PATTERN.finditer(text))
    if not matches:
        raise_batch_empty_error()

    # 2. A block runs from the end of its marker line to the start of the next marker, or to the end of the text
    blocks = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        blocks.append((match.group(1).rstrip(), text[match.end():end].strip("\r\n")))

    return blocks


_DESIGN_NOTES = """
# split_batch - the Text Cut at the Markers

## Purpose
Only the cutting; the paths are checked by `parse_batch_path`. The text before the first marker belongs to no file and
is dropped, as it is in the script.

## The Empty Lines Around a Content
The line ends and the empty lines at both ends of a block are cut off, so that a content does not start or end with a
blank line; `encode_content` then adds the one newline that a file ends with.
"""
