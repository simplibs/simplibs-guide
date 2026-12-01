from pathlib import Path
from typing import NoReturn
# Outers
from .....exceptions import GuideError


def raise_about_missing_error(
    path: Path,
) -> NoReturn:
    """Raise the error for the about template that does not exist.

    Args:
        path: Where the template was looked for.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR",
        what="The template of the token ABOUT does not exist.",
        value=str(path),
        expected="`files/ABOUT_SIMPLIBS.md.tmpl` in the folder `templates/` of the package",
        how_to_fix=(
            "Reinstall the library: `pip install --force-reinstall simplibs-guide`.",
            "In a clone of the repository, check that the file is in `src/simplibs/guide/templates/files/`.",
        ),
    )


_DESIGN_NOTES = """
# raise_about_missing_error — the Package Lacks One Template

## Purpose
The other templates are proven by the manifest. This one is not listed there, so its absence has its own code.
"""
