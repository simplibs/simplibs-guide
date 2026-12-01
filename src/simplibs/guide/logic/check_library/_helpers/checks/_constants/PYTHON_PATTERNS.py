import re
from typing import Final


PYTHON_PATTERNS: Final[dict[str, re.Pattern[str]]] = {
    "floor": re.compile(r">=\s*(\d+\.\d+)"),
    "badge": re.compile(r"badge/python-(\d+\.\d+)%2B"),
    "requires": re.compile(r"Requires Python (\d+\.\d+)\+"),
    "matrix": re.compile(r"python:\s*\[([^\]]*)\]"),
    "version": re.compile(r"\d+\.\d+"),
    "classifier": re.compile(r"Programming Language :: Python :: (\d+\.\d+)$"),
}
"""The places where a Python version is written: the lowest version of `requires-python`, the README badge, the sentence *Requires Python*, the matrix of `tests.yml`, a version inside it, and a classifier."""


_DESIGN_NOTES = """
# PYTHON_PATTERNS — Six Places, Six Patterns

## Purpose
A Python version is written in text of different kinds: TOML (`floor`, `classifier`), a badge and a sentence of
Markdown (`badge`, `requires`), and YAML (`matrix`). One pattern for each place finds the numbers, and `version`
reads the numbers out of the list the matrix found. The checks then compare the numbers, not the formats.

## Why Not a Parser
Only the lowest version and the list of versions are compared, and a parser for three formats would cost more than
six small patterns. A place that is written in a shape the pattern does not know is simply not compared.
"""
