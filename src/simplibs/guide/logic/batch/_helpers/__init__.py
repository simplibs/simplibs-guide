from .DEFAULT_BATCH_NAME import DEFAULT_BATCH_NAME
from .MARKER_PATTERN import MARKER_PATTERN
from .encode_content import encode_content
from .parse_batch_path import parse_batch_path
from .read_batch_text import read_batch_text
from .split_batch import split_batch


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
The small steps of a batch: the marker, cutting the text, reading the file, cleaning a path and turning a content into
bytes. Nothing here leaves the library.

## Internal Components Registry

| Component            | Type     | Description                                                                  |
| :------------------- | :------- | :--------------------------------------------------------------------------- |
| `DEFAULT_BATCH_NAME` | Constant | The name of the batch that is used when none is given.                       |
| `MARKER_PATTERN`     | Constant | The line that starts a file in a batch: `# >>> relative/path`.               |
| `split_batch`        | Function | Cuts the text into the paths and the contents of its files.                  |
| `read_batch_text`    | Function | Reads the batch file, with an error for a missing or unreadable one.         |
| `parse_batch_path`   | Function | Turns the text after a marker into a clean relative path, or raises.         |
| `encode_content`     | Function | The content of a file as bytes: empty stays empty, any other ends with a newline. |
"""
