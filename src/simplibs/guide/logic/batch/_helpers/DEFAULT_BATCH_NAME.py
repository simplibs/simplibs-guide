from typing import Final


DEFAULT_BATCH_NAME: Final[str] = "_create_files_batch.txt"
"""The batch that is used when none is named: the file the script `_create_files.py` of a library looks for."""


_DESIGN_NOTES = """
# DEFAULT_BATCH_NAME - the Batch Next to the Script

## Purpose
The same name as `BATCH_FILE` in the script template, written out again. A test keeps the two equal.
"""
