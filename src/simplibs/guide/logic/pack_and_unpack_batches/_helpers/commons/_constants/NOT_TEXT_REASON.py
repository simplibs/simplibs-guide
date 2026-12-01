from typing import Final


NOT_TEXT_REASON: Final[str] = "not UTF-8 text"
"""Why a file is left out of a batch when it is binary, cannot be read or is not UTF-8."""


_DESIGN_NOTES = """
# NOT_TEXT_REASON - Why a File Is Not a Block

## Purpose
One short phrase for the three ways a file is not text the batch can hold: it has a zero byte (binary), it is not valid UTF-8, or the disk refuses to read it. The report
names the file with this phrase, so the author sees what was left out and can judge whether it matters.
"""
