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
