from typing import Final


NOT_PYTHON_REASON: Final[str] = "not valid Python"
"""Why a `.py` file is left out of a bare batch: it cannot be parsed."""


_DESIGN_NOTES = """
# NOT_PYTHON_REASON - Why a Python File Is Not Stripped

## Purpose
The bare packing needs the parser to know what a docstring is. A file that does not parse (a half-written file, a template with a `.py` name) cannot be stripped, so it is left out and
named in the report with this phrase.
"""
