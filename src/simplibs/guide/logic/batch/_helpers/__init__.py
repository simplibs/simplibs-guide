from .MARKER_LINE_REASON import MARKER_LINE_REASON
from .MARKER_PATTERN import MARKER_PATTERN
from .NOT_PYTHON_REASON import NOT_PYTHON_REASON
from .NOT_TEXT_REASON import NOT_TEXT_REASON
from .encode_content import encode_content
from .find_comment_lines import find_comment_lines
from .find_python_docstrings import find_python_docstrings
from .find_string_lines import find_string_lines
from .is_within_depth import is_within_depth
from .layout_python_code import layout_python_code
from .make_batch_block import make_batch_block
from .pack_batch import pack_batch
from .parse_batch_path import parse_batch_path
from .read_batch_source import read_batch_source
from .read_batch_text import read_batch_text
from .split_batch import split_batch
from .strip_python_source import strip_python_source


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
The small steps of a batch: the marker, cutting the text, reading the file, cleaning a path and turning a content into
bytes. Nothing here leaves the library.

## Internal Components Registry

| Component            | Type     | Description                                                                  |
| :------------------- | :------- | :--------------------------------------------------------------------------- |
| `MARKER_PATTERN`     | Constant | The line that starts a file in a batch: `# >>> relative/path`.               |
| `split_batch`        | Function | Cuts the text into the paths and the contents of its files.                  |
| `read_batch_text`    | Function | Reads the batch file, with an error for a missing or unreadable one.         |
| `parse_batch_path`   | Function | Turns the text after a marker into a clean relative path, or raises.         |
| `encode_content`     | Function | The content of a file as bytes: empty stays empty, any other ends with a newline. |
| `NOT_TEXT_REASON`    | Constant | Why a file is left out of a batch: binary, not UTF-8 or unreadable.          |
| `MARKER_LINE_REASON` | Constant | Why a file is left out of a batch: one of its lines would be taken for a marker. |
| `read_batch_source`  | Function | Reads a file as the text of a block, or says that it is not text.            |
| `make_batch_block`   | Function | One file in a batch: its marker line and its content, cleaned as the splitting cleans it. |
| `is_within_depth`    | Function | Whether a file lies at most a given number of folders deep.                  |
| `NOT_PYTHON_REASON`  | Constant | Why a `.py` file is left out of a bare batch: it cannot be parsed.           |
| `pack_batch`         | Function | The core of both packings: the checks, the walk, the reading, the report and the writing. |
| `strip_python_source`| Function | Python source without its comment lines, docstrings and design notes.       |
| `find_python_docstrings` | Function | The docstrings of a module, its classes and its functions.               |
| `find_comment_lines` | Function | The lines that hold only a comment.                                          |
| `find_string_lines`  | Function | The lines inside a string that runs over several lines.                      |
| `layout_python_code` | Function | The empty lines of the code that is left.                                    |
"""
