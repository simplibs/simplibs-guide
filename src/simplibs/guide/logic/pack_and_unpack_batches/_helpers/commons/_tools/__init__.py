from .is_within_depth import is_within_depth
from .make_batch_block import make_batch_block
from .read_batch_source import read_batch_source


_DESIGN_NOTES = """
# Tools Sub-Package

## Purpose
The small steps that the code next to this folder calls. Nothing here leaves the library.

## Internal Components Registry

| Component           | Type     | Description                                                  |
| :------------------ | :------- | :----------------------------------------------------------- |
| `is_within_depth`   | Function | Tell whether a file lies at most `max_depth` folders deep.   |
| `make_batch_block`  | Function | Make the block of one file: its marker line and its content. |
| `read_batch_source` | Function | Read a file as the text of a block.                          |
"""
