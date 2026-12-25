# Outers
from ...types import Finding
from .._commons import make_finding


def check_legend_present(
    texts: dict[str, str],
) -> list[Finding]:
    """Check that the CHANGELOG ends with its legend.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        A finding `legend-missing` if `CHANGELOG.md` has no heading `## Legend`; nothing if the file is missing.
    """

    # 1. A missing file is the business of `check_files_exist`
    text = texts.get("CHANGELOG.md")
    if text is None or any(line.strip() == "## Legend" for line in text.splitlines()):
        return []

    return [make_finding("legend-missing", "CHANGELOG.md", "there is no section `## Legend`")]


_DESIGN_NOTES = """
# check_legend_present — the Signs Are Explained

## Purpose
The sections of the CHANGELOG are marked by emoji; the legend says what each means (4.6 of the structure guide).
"""
