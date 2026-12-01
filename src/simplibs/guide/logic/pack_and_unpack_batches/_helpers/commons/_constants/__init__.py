from .MARKER_LINE_REASON import MARKER_LINE_REASON
from .NOT_PYTHON_REASON import NOT_PYTHON_REASON
from .NOT_TEXT_REASON import NOT_TEXT_REASON


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component            | Type     | Description                                                                          |
| :------------------- | :------- | :----------------------------------------------------------------------------------- |
| `MARKER_LINE_REASON` | Constant | Why a file is left out of a batch when one of its lines would be taken for a marker. |
| `NOT_PYTHON_REASON`  | Constant | Why a `.py` file is left out of a bare batch: it cannot be parsed.                   |
| `NOT_TEXT_REASON`    | Constant | Why a file is left out of a batch when it is binary, cannot be read or is not UTF-8. |
"""
