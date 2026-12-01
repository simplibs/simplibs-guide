from typing import Final


MARKER_LINE_REASON: Final[str] = "has a line that starts with `# >>> `"
"""Why a file is left out of a batch when one of its lines would be taken for a marker."""


_DESIGN_NOTES = """
# MARKER_LINE_REASON - Why a File Would Be Split Wrongly

## Purpose
A file with a line that starts like a marker would be cut in two when the batch is made into files. The tool leaves such a file out and says so with this phrase.
"""
