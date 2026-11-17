from pathlib import Path
# Outers
from .._validations import raise_about_missing_error
# Inners
from .ABOUT_SOURCE import ABOUT_SOURCE


def read_about_text(
    templates_root: Path,
) -> str:
    """Read the template whose content is the token `ABOUT`.

    Args:
        templates_root: The folder with the templates.

    Returns:
        The text of `files/ABOUT_SIMPLIBS.md.tmpl`, unchanged.

    Raises:
        GuideError: If the template does not exist.
    """

    # 1. A missing template has its own message
    path = templates_root / ABOUT_SOURCE
    if not path.is_file():
        raise_about_missing_error(path)

    # 2. The text as it is; the line ends stay LF
    return path.read_bytes().decode("utf-8")


_DESIGN_NOTES = """
# read_about_text — the Text of One Token

## Purpose
`ABOUT` is the one token whose value is a file, not a word. The manifest does not list that file as a target, so
it is read here and checked here.
"""
