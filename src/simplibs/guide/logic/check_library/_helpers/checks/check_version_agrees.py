# Outers
from ...types import Finding
from .._commons import make_finding, read_pyproject
# Inners
from ._constants import RELEASE_HEADING_PATTERN
from ._tools import get_project_table


def check_version_agrees(
    texts: dict[str, str],
) -> list[Finding]:
    """Check that `version` in `pyproject.toml` is the newest release of the CHANGELOG.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        A finding `version-differs` if the two differ, or if one of them cannot be read; nothing if a file is missing.
    """

    # 1. Both files are needed; a missing one is the business of `check_files_exist`
    if "pyproject.toml" not in texts or "CHANGELOG.md" not in texts:
        return []

    # 2. The version of the package
    data = read_pyproject(texts["pyproject.toml"])
    if data is None:
        return [make_finding("version-differs", "pyproject.toml", "the file cannot be read as TOML")]
    version = get_project_table(data).get("version")

    # 3. The newest release is the first heading `## [x.y.z]`
    heading = RELEASE_HEADING_PATTERN.search(texts["CHANGELOG.md"])
    if heading is None:
        return [make_finding("version-differs", "CHANGELOG.md", "there is no release heading like `## [0.1.0] - 2026-01-31`")]
    if heading.group(1) != version:
        return [make_finding("version-differs", "CHANGELOG.md", f"the newest release is {heading.group(1)!r}, but `version` in pyproject.toml is {version!r}")]

    return []


_DESIGN_NOTES = """
# check_version_agrees — One Number in Two Places

## Purpose
`version` in `pyproject.toml` decides; the heading of the newest release in the CHANGELOG must say the same. The git
tag and the GitHub Release are outside the folder, so they stay in the manual list.

## A Damaged File
If `[project]` is not a table there is no `version`, and the finding says that `version` is `None`.
"""
