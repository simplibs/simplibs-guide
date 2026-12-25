# Outers
from ...types import Finding
from .._commons import make_finding
# Inners
from ._constants import LICENSE_YEAR_PATTERN, RELEASE_HEADING_PATTERN


def check_license_year_agrees(
    texts: dict[str, str],
) -> list[Finding]:
    """Check that the year of `LICENSE` is the year of the first release of the CHANGELOG.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        A finding `license-year-differs` if the years differ or `LICENSE` has no year; nothing if a file is missing
        or the release has no date yet (`TODO(simplibs)` is found by its own check).
    """

    # 1. Both files are needed
    if "LICENSE" not in texts or "CHANGELOG.md" not in texts:
        return []

    # 2. The year of the first release, whose section is the last one; a heading without a date has none to compare
    headings = list(RELEASE_HEADING_PATTERN.finditer(texts["CHANGELOG.md"]))
    if not headings or headings[-1].group(2) is None:
        return []

    # 3. The year of the licence
    licence = LICENSE_YEAR_PATTERN.search(texts["LICENSE"])
    if licence is None:
        return [make_finding("license-year-differs", "LICENSE", "there is no line `Copyright (c) <year>`")]
    if licence.group(1) != headings[-1].group(2):
        return [make_finding("license-year-differs", "LICENSE", f"the year is {licence.group(1)}, but the first release is dated {headings[-1].group(2)}")]

    return []


_DESIGN_NOTES = """
# check_license_year_agrees — the Year of the First Release

## Purpose
The generator writes the year it runs in. If the first release comes a year later, the author sets the year by hand
and this check reports the difference until the two agree.
"""
