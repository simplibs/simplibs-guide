import re

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons import MARKER_PATTERN

# Lines that start a file, and the text that is taken as the path (the spaces after it are not part of it).
MARKERS = [
    ("# >>> a.py", "a.py"),
    ("# >>> src/pkg/a.py", "src/pkg/a.py"),
    ("# >>> a.py   ", "a.py"),
    ("# >>> a.py\t", "a.py"),
    ("# >>> a b/c d.txt", "a b/c d.txt"),
    ("# >>>  a.py", " a.py"),
]

# Lines that look like a marker and are none.
NOT_MARKERS = [
    "#>>> a.py",
    "# >>>a.py",
    "## >>> a.py",
    "#  >>> a.py",
    " # >>> a.py",
    "text # >>> a.py",
    "# >> a.py",
    "# >>> ",
    "# >>>",
    "",
]


@pytest.mark.parametrize(("line", "path"), MARKERS)
def test_a_marker_line_gives_its_path(line: str, path: str) -> None:
    match = MARKER_PATTERN.search(line)

    assert match is not None
    assert match.group(1) == path


@pytest.mark.parametrize("line", NOT_MARKERS)
def test_these_lines_are_no_marker(line: str) -> None:
    assert MARKER_PATTERN.search(line) is None


def test_only_a_line_that_begins_with_the_marker_counts_inside_a_text() -> None:
    text = "before\n# >>> a.py\nx # >>> not.py\n  # >>> indented.py\n# >>> b.py\n"

    assert MARKER_PATTERN.findall(text) == ["a.py", "b.py"]


def test_the_pattern_works_on_every_line_of_a_text() -> None:
    assert MARKER_PATTERN.flags & re.MULTILINE
